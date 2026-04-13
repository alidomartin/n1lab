# =============================================================================
# N1 PERFORMANCE LAB | NU Volleyball — Biomechanical Signature Chart
# Script:  scripts/generate_fv_report.R
# Output:  outputs/nu_vball_signatures.png
#
# Generates a minimalist, social-media-ready force-time "signature" panel
# for 6 athletes.  Relative force (N/kg) is plotted against normalised
# time (0–100 %) for each jump trial.  The horizontal reference line at
# y = 9.81 N/kg represents one body-weight equivalent.
#
# DATA MODES
#   • REAL DATA  – drop a CSV into data_raw/ and set USE_REAL_DATA <- TRUE
#                  Required columns: athlete_id, time_pct, relative_force
#   • DEMO DATA  – USE_REAL_DATA <- FALSE  (default)
#                  Generates physiologically plausible synthetic CMJ curves
# =============================================================================

library(ggplot2)
library(dplyr)

# ── Configuration ─────────────────────────────────────────────────────────────

USE_REAL_DATA  <- FALSE
DATA_FILE      <- "data_raw/nu_vball_force.csv"
OUTPUT_FILE    <- "outputs/nu_vball_signatures.png"
OUTPUT_WIDTH   <- 1080   # px  (Instagram square / 1:1)
OUTPUT_HEIGHT  <- 1080   # px
OUTPUT_DPI     <- 150

# ── 1. Data ───────────────────────────────────────────────────────────────────

if (USE_REAL_DATA) {

  nu_vball_signatures <- read.csv(DATA_FILE) |>
    select(athlete_id, time_pct, relative_force)

} else {

  # Synthetic CMJ (countermovement jump) force-time curves.
  # Each athlete is modelled through five biomechanical phases:
  #   quiet standing → unweighting → braking → propulsion → flight + landing
  simulate_cmj <- function(athlete_id,
                           peak_force_multiplier = 2.4,
                           unweight_depth        = 0.72,
                           propulsion_width      = 0.18,
                           noise_sd              = 0.08,
                           seed                  = 42) {
    set.seed(seed)
    BW <- 9.81   # N/kg  (1 × body weight)
    t  <- seq(0, 1, length.out = 300)

    # --- Phase envelopes (all expressed as fractions of total time) ----------
    # Quiet stand: 0–0.12
    quiet <- ifelse(t <= 0.12, BW, 0)

    # Unweighting dip: Gaussian trough centred at 0.22
    unweight <- BW * unweight_depth *
      exp(-0.5 * ((t - 0.22) / 0.06)^2)
    unweight <- ifelse(t > 0.10 & t < 0.35, -BW + unweight, 0)

    # Braking rise: linear ramp from 0.28 → 0.45
    braking <- ifelse(t >= 0.28 & t <= 0.45,
                      BW + BW * 0.6 * (t - 0.28) / (0.45 - 0.28), 0)

    # Propulsion peak: Gaussian centred at 0.52
    propulsion <- peak_force_multiplier * BW *
      exp(-0.5 * ((t - 0.52) / propulsion_width)^2)
    propulsion <- ifelse(t >= 0.38 & t <= 0.72, propulsion, 0)

    # Flight (zero force): 0.72–0.82
    flight <- ifelse(t >= 0.72 & t <= 0.82, 0, NA)

    # Landing spike: sharp Gaussian at 0.84 then decay to BW
    landing_spike <- 2.1 * BW * exp(-0.5 * ((t - 0.84) / 0.015)^2)
    landing_decay <- BW + (2.1 * BW - BW) *
      exp(-12 * (t - 0.84)) * (t > 0.84)
    landing <- ifelse(t >= 0.82 & t <= 1.00,
                      pmax(landing_spike, landing_decay * (t > 0.84)), 0)

    # --- Blend phases --------------------------------------------------------
    force <- quiet
    force[t > 0.10 & t < 0.35] <- BW + unweight[t > 0.10 & t < 0.35]
    force[t >= 0.35 & t < 0.55] <- propulsion[t >= 0.35 & t < 0.55]
    force[t >= 0.55 & t < 0.72] <- propulsion[t >= 0.55 & t < 0.72]
    force[t >= 0.72 & t <= 0.82] <- 0
    force[t > 0.82] <- landing[t > 0.82]

    # Smooth & add biological noise
    force <- stats::filter(force, rep(1 / 7, 7), circular = TRUE)
    force <- as.numeric(force) + rnorm(length(t), 0, noise_sd)
    force <- pmax(force, 0)   # force cannot be negative on a force plate

    data.frame(
      athlete_id     = athlete_id,
      time_pct       = t * 100,
      relative_force = force
    )
  }

  # Six athlete profiles (named as per README)
  athlete_params <- list(
    list(id = "Buddin",     peak = 2.60, depth = 0.70, width = 0.17, seed = 11),
    list(id = "Ancheta",    peak = 2.35, depth = 0.75, width = 0.19, seed = 22),
    list(id = "Disquitado", peak = 2.50, depth = 0.68, width = 0.16, seed = 33),
    list(id = "Athlete 4",  peak = 2.20, depth = 0.80, width = 0.20, seed = 44),
    list(id = "Athlete 5",  peak = 2.70, depth = 0.65, width = 0.15, seed = 55),
    list(id = "Athlete 6",  peak = 2.45, depth = 0.73, width = 0.18, seed = 66)
  )

  nu_vball_signatures <- do.call(rbind, lapply(athlete_params, function(p) {
    simulate_cmj(p$id, p$peak, p$depth, p$width, seed = p$seed)
  }))

  nu_vball_signatures$athlete_id <- factor(
    nu_vball_signatures$athlete_id,
    levels = sapply(athlete_params, `[[`, "id")
  )
}

# ── 2. Plot ───────────────────────────────────────────────────────────────────

p <- ggplot(nu_vball_signatures, aes(x = time_pct, y = relative_force)) +

  # The Signature Line
  geom_line(linewidth = 1.1, color = "#1A1A1A") +

  # Body-weight reference
  geom_hline(yintercept = 9.81,
             linetype   = "solid",
             color      = "#D1D1D1",
             linewidth  = 0.3) +

  # One panel per athlete (3-column grid)
  facet_wrap(~athlete_id, ncol = 3) +

  # Axes: show BW tick on y; suppress x clutter
  scale_y_continuous(
    breaks = c(0, 9.81),
    labels = c("0", "BW")
  ) +
  scale_x_continuous(
    breaks = c(0, 50, 100),
    labels = c("0", "50", "100%")
  ) +

  # Minimalist "Signature" aesthetic
  theme_void() +
  theme(
    plot.background  = element_rect(fill = "#F5F5F0", color = NA),
    plot.margin      = margin(20, 20, 20, 20),
    strip.text       = element_text(
      family = "Helvetica", face = "bold", size = 10,
      margin = margin(b = 10)
    ),
    panel.spacing    = unit(2, "lines"),
    axis.text        = element_text(
      family = "Helvetica", color = "#999999", size = 7
    ),
    plot.caption     = element_text(
      family = "Helvetica", color = "#999999", size = 7,
      hjust  = 0.5, margin = margin(t = 12)
    )
  ) +

  labs(caption = "N1 PERFORMANCE LAB | BIOMECHANICAL SIGNATURES")

# ── 3. Export ─────────────────────────────────────────────────────────────────

ggsave(
  filename = OUTPUT_FILE,
  plot     = p,
  width    = OUTPUT_WIDTH  / OUTPUT_DPI,
  height   = OUTPUT_HEIGHT / OUTPUT_DPI,
  dpi      = OUTPUT_DPI,
  units    = "in",
  bg       = "#F5F5F0"
)

message("Saved → ", OUTPUT_FILE)
