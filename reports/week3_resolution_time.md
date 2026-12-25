
# Week 3 — Resolution Time Regression Report

## 1. Objective

Estimate ticket resolution duration in hours using information
available at ticket creation.

## 2. Target Definition

resolution_hours = resolved_at - created_at

The target is measured in elapsed hours.
Negative durations and invalid timestamps were excluded.

Training cutoff: 2023-09-20 11:09:00+00:00
Validation outcomes observed through: 2025-02-22 17:58:00

Training rows: 176,244
Validation rows: 37,817

## 3. Feature Engineering

- Frozen Sentence Transformer embeddings (384 dimensions)
- Ticket creation hour
- Ticket creation day of week
- Clean text length

Total features: 387

Post-resolution information was not used as a model input.

## 4. Model Comparison

           Model  MAE_hours  Median_AE_hours  Training_time_seconds  Validation_inference_seconds  Inference_ms_per_ticket
Ridge_Log_Target  69.967664        21.251311               1.032727                      0.050335                 0.001331
    Dummy_Median  81.623877        26.483333               0.097152                      0.000000                 0.000000
           Ridge  82.308225        52.803387               1.204214                      0.067134                 0.001775

## 5. Best Model

Ridge Regression with log-transformed target.

Validation MAE: 69.97 hours
Validation Median Absolute Error: 21.25 hours

MAE improvement over median baseline: 14.3%

## 6. Error Analysis

Underestimation rate: 51.96%

 duration_group  ticket_count  mean_actual_hours  mean_predicted_hours  MAE_hours  median_absolute_error  mean_residual_hours  underestimation_rate
     0-24 hours         17669           8.431620             21.674368  14.708139              10.239101           -13.242748             16.056370
    24-72 hours          8474          45.939234             37.609402  28.883127              23.997268             8.329832             74.769884
   72-168 hours          5426         111.438312             66.938690  65.291942              61.669602            44.499623             80.446001
Above 168 hours          6248         369.173637             85.048752 286.021020             214.736895           284.124879             97.823303

## 7. Category-Level Analysis

               category  ticket_count  actual_mean_hours  predicted_mean_hours  MAE_hours  median_AE_hours  underestimation_rate
                Refunds          3205         130.000244             71.268814  92.598475        41.393457             53.541342
               Security          3352         138.160601             86.218430  88.167449        33.718753             55.071599
          Bugs & Errors          3376         100.326274             46.551918  76.682540        26.492026             52.547393
              Data Sync          3434          89.816885             40.021152  72.060120        22.069536             50.291206
            Performance          3384          85.793307             32.705776  71.382325        22.314823             51.566194
     Account Management          3823          91.087780             43.648785  66.409938        16.506940             52.759613
                Billing          3580          82.970750             36.685143  64.872188        18.805487             51.955307
Authentication & Access          3341          76.088362             30.244442  62.615684        18.085180             51.541455
     Integrations & API          3467          72.007148             25.225487  62.142194        18.941206             49.956735
    Onboarding & How-To          3467          70.009057             24.164587  58.318664        12.703243             52.379579
           Subscription          3388          70.974297             30.427174  56.905200        15.620176             50.029516

## 8. Priority-Level Analysis

priority  ticket_count  actual_mean_hours  predicted_mean_hours  MAE_hours  median_AE_hours  underestimation_rate
  Urgent          4423          84.345957             53.742786  74.881013        27.528345             37.282388
    High          9797          98.498556             51.472729  74.496796        24.340367             48.402572
  Medium         12880         100.069830             43.258419  73.404140        22.176808             56.428571
     Low         10717          76.754372             27.723183  59.669496        13.984038             55.901838

## 9. Assigned-Team Analysis

 assigned_team  ticket_count  actual_mean_hours  predicted_mean_hours  MAE_hours  underestimation_rate
       Billing          6048         101.786943             50.001835  76.686323             52.232143
   Engineering          8777          89.050072             35.220627  74.659532             48.444799
      Security          2900         136.254914             83.472336  87.435119             54.551724
Tier 1 Support         12526          64.557733             23.428064  54.547132             50.638672
Tier 2 Support          7566         112.151626             59.369312  77.988677             57.018239

Assigned team was used for diagnostic analysis only,
not as a regression input.

## 10. Major Findings

1. Log-transformed Ridge achieved the lowest validation MAE.
2. The model improved on the median baseline.
3. Long-duration tickets were substantially underestimated.
4. Tickets above 168 hours had a 97.82% underestimation rate.
5. Refunds and Security categories had the highest category-level MAE.
6. Security had the highest assigned-team MAE.
7. Text embeddings and basic creation-time features do not capture
   all operational factors affecting resolution time.

## 11. Limitations

- Long-duration ticket prediction remains unreliable.
- Large prediction errors strongly affect MAE.
- The current feature set contains limited operational information.
- Group-level differences do not establish causal explanations.
- Validation performance does not establish production readiness.

## 12. Conclusion

The log-transformed Ridge model outperformed the median baseline
on the validation set. However, its performance on long-running
tickets remains weak.

Further feature investigation, error reduction, and validation
are required before operational deployment.
