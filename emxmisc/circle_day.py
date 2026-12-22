#!/usr/bin/env python3
"""
  circular_day_mean(days, cycle_length=365):
  circular_day_mean_3d(days, cycle_length=365):
"""
import math

def circular_day_mean(days, cycle_length=365):
    """Return the circular mean day, on a 1-based day-of-cycle scale."""
    if not days:
        raise ValueError("days must contain at least one value")

    angles = [
        2 * math.pi * (((day - 1) % cycle_length) / cycle_length)
        for day in days
    ]

    mean_sin = sum(math.sin(a) for a in angles) / len(angles)
    mean_cos = sum(math.cos(a) for a in angles) / len(angles)

    # If vectors cancel out, the circular mean is undefined.
    if math.isclose(mean_sin, 0.0, abs_tol=1e-12) and math.isclose(
        mean_cos, 0.0, abs_tol=1e-12
    ):
        return None

    mean_angle = math.atan2(mean_sin, mean_cos) % (2 * math.pi)
    return 1 + cycle_length * mean_angle / (2 * math.pi)

def circular_day_mean_3d(days, cycle_length=365):
    import numpy as np
    """
    days: array shaped (day, lat, lon); NaNs are ignored.
    Returns: array shaped (lat, lon), with NaN where the mean is undefined.
    """
    days = np.asarray(days, dtype=float)

    # Convert 1-based day numbers to angles; preserve missing values.
    angles = 2 * np.pi * (np.mod(days - 1, cycle_length) / cycle_length)

    mean_sin = np.nanmean(np.sin(angles), axis=2)
    mean_cos = np.nanmean(np.cos(angles), axis=2)

    mean_angle = np.mod(np.arctan2(mean_sin, mean_cos), 2 * np.pi)
    result = 1 + cycle_length * mean_angle / (2 * np.pi)

    # Opposing directions have no well-defined circular mean.
    undefined = np.hypot(mean_sin, mean_cos) < 1e-12
    return np.where(undefined, np.nan, result)

if __name__ == '__main__':
  import numpy as np
  days = [1, 370, 375]
  print(circular_day_mean(days, cycle_length=365))  # About 5.3

  days3d =  np.ones([10,10,3])
  days3d[1,1,:] = [ 1, 1, 375]
  print(circular_day_mean(days, cycle_length=365))  # About 5.3
