# ===========================================================
# CMJ FORCE-TIME CURVE — KEY PHASE MARKERS (a–g)
# NU Men's Volleyball | N1 Performance Lab
# ===========================================================
#
# Reproduces the annotated force-time curve from McMahon et al.
# for 6 athletes, labeling 7 key phase markers:
#
#   a = Start of jump        (movement onset — force at BW)
#   b = Peak negative force  (minimum GRF during unweighting)
#   c = Peak negative vel.   (max downward velocity; GRF crosses BW ↑)
#   d = Peak force           (maximum GRF during propulsion)
#   e = Peak negative pos.   (lowest COM; velocity = 0)
#   f = Peak velocity        (max upward velocity; GRF crosses BW ↓)
#   g = Takeoff              (GRF = 0)
#
# DATA INPUT
#   Real data  → set USE_REAL_DATA <- TRUE and place Hawkin Dynamics
#                CSV exports in data_raw/ (one file per athlete).
#   Demo mode  → set USE_REAL_DATA <- FALSE (default). Realistic
#                synthetic curves are generated automatically.
#
# OUTPUT
#   outputs/cmj_key_points_6athletes.png  (2 × 3 panel)
#
# Reference: McMahon et al. (2018) — Phases of the CMJ
#            doi: 10.3390/sports6040128
# ===========================================================

library(tidyverse)
library(patchwork)

# -----------------------------------------------------------
# CONFIG
# -----------------------------------------------------------
USE_REAL_DATA <- FALSE      # flip to TRUE when CSVs are ready
OUTPUT_DIR    <- "outputs"
dir.create(OUTPUT_DIR, showWarnings = FALSE, recursive = TRUE)

# -----------------------------------------------------------
# ATHLETE ROSTER
# Update names and csv_file paths when switching to real data.
# CSV files should be Hawkin Dynamics standard exports placed
# in data_raw/.
# -----------------------------------------------------------
athletes <- tibble(
  name     = c("Buddin", "Ancheta", "Disquitado",
               "Athlete 4", "Athlete 5", "Athlete 6"),
  csv_file = file.path("data_raw",
               c("buddin_cmj.csv", "ancheta_cmj.csv", "disquitado_cmj.csv",
                 "athlete4_cmj.csv", "athlete5_cmj.csv", "athlete6_cmj.csv"))
)

# ===========================================================
# SECTION 1 — REAL DATA FUNCTIONS (Hawkin Dynamics CSV)
# ===========================================================

#' Read a Hawkin Dynamics CMJ CSV export.
#'
#' Handles the standard HD multi-row header. Selects the
#' combined (total) GRF column.
#'
#' @param path  Path to the CSV file.
#' @return tibble with columns `time` (s) and `force` (N).
read_hd_cmj <- function(path) {
  lines <- readLines(path, n = 15, warn = FALSE)

  # Locate the row that starts the numeric data
  header_row <- which(grepl("(?i)^\\s*time", lines))[1]
  skip_n     <- if (is.na(header_row)) 1L else header_row - 1L

  raw <- read.csv(path, skip = skip_n, check.names = FALSE,
                  stringsAsFactors = FALSE)

  # Rename: first col = time, find combined/total GRF col
  names(raw) <- tolower(trimws(names(raw)))
  grf_col    <- grep("combined|total|^grf$", names(raw), value = TRUE)[1]
  if (is.na(grf_col)) grf_col <- names(raw)[4]   # fallback: 4th col

  raw %>%
    select(time = 1, force = all_of(grf_col)) %>%
    mutate(time = as.numeric(time), force = as.numeric(force)) %>%
    filter(!is.na(time), !is.na(force), force >= 0)
}

#' Extract 7 key CMJ phase markers from a force-time series.
#'
#' @param df          tibble with `time` (s) and `force` (N).
#' @param quiet_s     Duration of quiet standing used to estimate BW (s).
#' @param onset_thr   Force threshold below BW to define movement onset (N).
#' @param flight_thr  Force threshold to define takeoff (N).
#' @return list: curve (normalised tibble), markers (tibble), bw (N).
find_phase_markers <- function(df,
                                quiet_s    = 0.5,
                                onset_thr  = 20,
                                flight_thr = 20) {

  # ---- Bodyweight & mass -----------------------------------
  bw   <- mean(df$force[df$time <= quiet_s], na.rm = TRUE)
  mass <- bw / 9.81
  dt   <- mean(diff(df$time), na.rm = TRUE)

  # ---- Kinematics (trapezoidal / cumulative sum) -----------
  acc <- (df$force - bw) / mass          # net vertical acceleration (m/s²)
  vel <- cumsum(acc) * dt                 # COM velocity (m/s), ~0 at start
  pos <- cumsum(vel) * dt                 # COM displacement (m), 0 at start

  df <- df %>% mutate(vel = vel, pos = pos)

  # ---- Movement onset (a) ----------------------------------
  onset_idx <- which(df$force < (bw - onset_thr))[1]
  if (is.na(onset_idx)) onset_idx <- 1L

  # ---- Takeoff (g): first sample < flight_thr after onset --
  post       <- df[onset_idx:nrow(df), ]
  flight_idx <- which(post$force < flight_thr)[1]
  if (is.na(flight_idx)) flight_idx <- nrow(post)
  df_move    <- post[1:flight_idx, ]

  # ---- Normalise time to 0–100 % movement time -------------
  t0 <- df_move$time[1]
  t1 <- df_move$time[nrow(df_move)]
  df_move <- df_move %>%
    mutate(time_pct = (time - t0) / (t1 - t0) * 100)

  # ---- Locate markers --------------------------------------
  idx <- list(
    a = 1L,
    b = which.min(df_move$force),     # peak negative force
    c = which.min(df_move$vel),       # peak negative velocity
    d = which.max(df_move$force),     # peak force
    e = which.min(df_move$pos),       # peak negative position
    f = which.max(df_move$vel),       # peak velocity
    g = nrow(df_move)
  )

  markers <- tibble(
    label    = names(idx),
    time_pct = map_dbl(idx, ~ df_move$time_pct[.x]),
    force    = map_dbl(idx, ~ df_move$force[.x])
  ) %>%
    mutate(
      nx = c(-4,  1,  3, -5,  4,  3,  2),    # label nudge x (% units)
      ny = c(120,-140, 120, 110, 110, 120,-100) # label nudge y (N)
    )

  list(curve = df_move, markers = markers, bw = bw)
}

# ===========================================================
# SECTION 2 — SYNTHETIC DATA (demo)
# ===========================================================

#' Generate a biomechanically realistic CMJ force-time curve.
#'
#' Uses a detailed spline control-point model that reproduces the
#' characteristic double-peak shape and correct phase sequence.
#'
#' @param bw      Bodyweight (N)
#' @param f_min   Peak unweighting force / min GRF (N)
#' @param f_peak  Peak propulsive force (N)
#' @param seed    Random seed for minor inter-trial jitter
#' @param n       Number of time points (resolution)
#' @return list: curve (tibble), markers (tibble), bw (N)
make_cmj_curve <- function(bw, f_min, f_peak, seed = 42, n = 1000) {
  set.seed(seed)
  mass <- bw / 9.81

  # Small timing jitter to differentiate athletes
  jit <- function(x, s = 0.012) x + rnorm(1, 0, s)

  # Key timepoints (fraction of 0–1 movement time)
  tb <- jit(0.20)   # peak negative force
  tc <- jit(0.40)   # peak negative velocity  (GRF = BW ↑)
  td <- jit(0.60)   # peak force
  te <- jit(0.66)   # peak negative position
  ts <- jit(0.76)   # secondary shoulder (double-peak)
  tf <- jit(0.88)   # peak velocity           (GRF = BW ↓)
  tg <- 1.00        # takeoff

  f_e  <- f_peak * runif(1, 0.960, 0.985)   # ~peak at lowest position
  f_sh <- bw + (f_peak - bw) * runif(1, 0.40, 0.50)  # shoulder force

  # Control points defining the curve shape
  ctrl <- tibble(
    t = c(
      0.00,                      # a  — standing at BW
      tb * 0.40,                 # initial slope into unweighting
      tb * 0.75,                 # approaching trough
      tb,                        # b  — peak negative force
      tb * 1.38,                 # recovery begins
      tc * 0.85,                 # approaching BW
      tc,                        # c  — peak negative velocity (BW crossing)
      (tc + td) * 0.48,          # rising braking force
      td,                        # d  — peak force
      te,                        # e  — peak negative position
      ts,                        # secondary shoulder
      (ts + tf) * 0.55,          # descending toward BW
      tf,                        # f  — peak velocity (BW crossing)
      tf + (tg - tf) * 0.45,    # final drop
      tg                         # g  — takeoff
    ),
    f = c(
      bw,                        # a
      bw * 0.70,
      bw * 0.30,
      f_min,                     # b
      bw * 0.38,
      bw * 0.75,
      bw,                        # c
      bw * 2.05,
      f_peak,                    # d
      f_e,                       # e
      f_sh,                      # shoulder
      (f_sh + bw) * 0.58,
      bw,                        # f
      bw * 0.30,
      0                          # g
    )
  ) %>%
    arrange(t) %>%
    distinct(t, .keep_all = TRUE)

  # Smooth interpolation (monotone Hermite prevents overshoot)
  t_seq <- seq(0, 1, length.out = n)
  spl   <- splinefun(ctrl$t, ctrl$f, method = "monoH.FC")
  frc   <- pmax(spl(t_seq), 0)

  # Kinematics
  dt  <- 1 / (n - 1)           # each step = 1/(n-1) of movement time
  acc <- (frc - bw) / mass
  vel <- cumsum(acc) * dt
  pos <- cumsum(vel) * dt

  df <- tibble(time_pct = t_seq * 100, force = frc, vel = vel, pos = pos)

  # Locate markers
  idx <- list(
    a = 1L,
    b = which.min(frc),
    c = which.min(vel),
    d = which.max(frc),
    e = which.min(pos),
    f = which.max(vel),
    g = n
  )

  markers <- tibble(
    label    = names(idx),
    time_pct = map_dbl(idx, ~ df$time_pct[.x]),
    force    = map_dbl(idx, ~ df$force[.x])
  ) %>%
    mutate(
      nx = c(-4,  1,  3, -5,  4,  3,  2),
      ny = c(120,-140, 120, 110, 110, 120,-100)
    )

  list(curve = df, markers = markers, bw = bw)
}

# Demo parameters — 6 NU Men's Volleyball athletes
# Bodyweight 700–850 N (71–87 kg), typical UAAP men's volleyball
# Replace with real athlete names and measured values
demo_params <- tribble(
  ~name,          ~bw,  ~f_min, ~f_peak, ~seed,
  "Buddin",        754,   142,   1876,      1,
  "Ancheta",       706,   178,   1654,      2,
  "Disquitado",    784,   125,   2012,      3,
  "Athlete 4",     843,   165,   1923,      4,
  "Athlete 5",     716,   155,   1745,      5,
  "Athlete 6",     769,   189,   1832,      6
)

# ===========================================================
# SECTION 3 — BUILD DATA
# ===========================================================

if (USE_REAL_DATA) {
  message("Reading real Hawkin Dynamics CSV files from data_raw/ ...")
  all_data <- map2(athletes$csv_file, athletes$name, function(fp, nm) {
    message("  → ", nm, " (", fp, ")")
    df <- read_hd_cmj(fp)
    find_phase_markers(df)
  })
  names(all_data) <- athletes$name

} else {
  message("Generating synthetic demo data for 6 athletes ...")
  all_data <- pmap(demo_params,
                   function(name, bw, f_min, f_peak, seed)
                     make_cmj_curve(bw, f_min, f_peak, seed))
  names(all_data) <- demo_params$name
}

# ===========================================================
# SECTION 4 — PLOT
# ===========================================================

#' Plot a single athlete's CMJ force-time curve with 7 markers.
plot_cmj_panel <- function(data, athlete_name) {
  crv <- data$curve
  pts <- data$markers
  bw  <- data$bw

  y_max <- ceiling(max(crv$force, na.rm = TRUE) / 250) * 250 + 150

  ggplot() +
    # Bodyweight reference (dotted)
    geom_hline(yintercept = bw, linetype = "dotted",
               color = "black", linewidth = 0.45) +
    # Force-time curve
    geom_line(data = crv,
              aes(x = time_pct, y = force),
              color = "black", linewidth = 0.90) +
    # Key-point markers
    geom_point(data = pts,
               aes(x = time_pct, y = force),
               shape = 21, fill = "black", color = "black", size = 3.2) +
    # Labels (bold italic, individually nudged)
    geom_text(data = pts,
              aes(x = time_pct + nx,
                  y = force    + ny,
                  label = label),
              fontface = "bold.italic", size = 3.8) +
    scale_x_continuous(
      breaks = seq(0, 100, 20),
      limits = c(-3, 105),
      expand = c(0, 0)
    ) +
    scale_y_continuous(
      breaks = seq(0, 2500, 500),
      limits = c(-50, y_max),
      expand = c(0, 0)
    ) +
    labs(
      title = athlete_name,
      x     = "Time (% of movement time)",
      y     = "Force (N)"
    ) +
    theme_classic(base_size = 10) +
    theme(
      plot.title   = element_text(face = "bold", size = 11,
                                  hjust = 0.5, margin = margin(b = 4)),
      axis.title   = element_text(face = "bold", size = 9.5),
      axis.text    = element_text(size = 8.5, color = "black"),
      axis.line    = element_line(color = "black", linewidth = 0.4),
      axis.ticks   = element_line(color = "black", linewidth = 0.4),
      panel.border = element_blank(),
      plot.margin  = margin(8, 12, 6, 8)
    )
}

# Generate all 6 individual panels
plot_list <- imap(all_data, plot_cmj_panel)

# Combine into a 2 × 3 grid
combined_plot <- wrap_plots(plot_list, ncol = 3) +
  plot_annotation(
    title    = "CMJ Force-Time Curve — Key Phase Markers",
    subtitle = "NU Men's Volleyball \u2022 N1 Performance Lab",
    caption  = paste0(
      "a = Jump Start  \u2502  b = Peak Negative Force  \u2502  ",
      "c = Peak Negative Velocity  \u2502  d = Peak Force  \u2502  ",
      "e = Peak Negative Position  \u2502  f = Peak Velocity  \u2502  ",
      "g = Takeoff\n",
      "Dotted line = Bodyweight reference"
    ),
    theme = theme(
      plot.title    = element_text(face = "bold", size = 14, hjust = 0),
      plot.subtitle = element_text(size = 10, hjust = 0,
                                   margin = margin(b = 10)),
      plot.caption  = element_text(size = 7.5, hjust = 0,
                                   margin = margin(t = 8),
                                   color = "grey30")
    )
  )

# ===========================================================
# SECTION 5 — SAVE
# ===========================================================

out_path <- file.path(OUTPUT_DIR, "cmj_key_points_6athletes.png")

ggsave(
  filename = out_path,
  plot     = combined_plot,
  width    = 15,
  height   = 10,
  dpi      = 300,
  bg       = "white"
)

message("\nSaved: ", out_path)
message("To use real data: set USE_REAL_DATA <- TRUE and place Hawkin Dynamics")
message("CSV exports in data_raw/ using the filenames in the `athletes` tibble.")
