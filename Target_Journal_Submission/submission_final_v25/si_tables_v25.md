# Supporting Information: Supporting Tables S1–S25 (generated from the result files)

## Table S1a. The 14 disease tests (28 classifiers): training data, out-of-fold AUROC and training operating point

| test          | model   |   cohorts |   n_cases |   n_controls |   auroc |   train_fpr |   train_sens | training cohorts                                                                                                                              |
|:--------------|:--------|----------:|----------:|-------------:|--------:|------------:|-------------:|:----------------------------------------------------------------------------------------------------------------------------------------------|
| CRC           | lasso   |        10 |       658 |          651 |   0.753 |       0.101 |        0.447 | FengQ_2015, GuptaA_2019, HanniganGD_2017, ThomasAM_2018a, ThomasAM_2018b, VogtmannE_2016, WirbelJ_2018, YachidaS_2019, YuJ_2015, ZellerG_2014 |
| CRC           | rf      |        10 |       658 |          651 |   0.759 |       0.101 |        0.488 | FengQ_2015, GuptaA_2019, HanniganGD_2017, ThomasAM_2018a, ThomasAM_2018b, VogtmannE_2016, WirbelJ_2018, YachidaS_2019, YuJ_2015, ZellerG_2014 |
| adenoma       | lasso   |         5 |       209 |          424 |   0.607 |       0.101 |        0.239 | FengQ_2015, HanniganGD_2017, ThomasAM_2018a, YachidaS_2019, ZellerG_2014                                                                      |
| adenoma       | rf      |         5 |       209 |          424 |   0.444 |       0.101 |        0.072 | FengQ_2015, HanniganGD_2017, ThomasAM_2018a, YachidaS_2019, ZellerG_2014                                                                      |
| IBD           | lasso   |         4 |       216 |          109 |   0.796 |       0.101 |        0.491 | HMP_2019_ibdmdb, HallAB_2017, IjazUZ_2017, NielsenHB_2014                                                                                     |
| IBD           | rf      |         4 |       216 |          109 |   0.690 |       0.101 |        0.333 | HMP_2019_ibdmdb, HallAB_2017, IjazUZ_2017, NielsenHB_2014                                                                                     |
| T2D           | lasso   |         4 |       792 |          875 |   0.633 |       0.101 |        0.213 | KarlssonFH_2013, MetaCardis_2020_a, QinJ_2012, SankaranarayananK_2015                                                                         |
| T2D           | rf      |         4 |       792 |          875 |   0.630 |       0.101 |        0.187 | KarlssonFH_2013, MetaCardis_2020_a, QinJ_2012, SankaranarayananK_2015                                                                         |
| IGT           | lasso   |         3 |       345 |          692 |   0.537 |       0.101 |        0.142 | HMP_2019_t2d, KarlssonFH_2013, MetaCardis_2020_a                                                                                              |
| IGT           | rf      |         3 |       345 |          692 |   0.447 |       0.101 |        0.081 | HMP_2019_t2d, KarlssonFH_2013, MetaCardis_2020_a                                                                                              |
| CAD           | lasso   |         1 |       269 |          642 |   0.708 |       0.101 |        0.357 | MetaCardis_2020_a                                                                                                                             |
| CAD           | rf      |         1 |       269 |          642 |   0.688 |       0.101 |        0.286 | MetaCardis_2020_a                                                                                                                             |
| HF            | lasso   |         1 |        95 |          642 |   0.721 |       0.101 |        0.316 | MetaCardis_2020_a                                                                                                                             |
| HF            | rf      |         1 |        95 |          642 |   0.748 |       0.101 |        0.379 | MetaCardis_2020_a                                                                                                                             |
| ACVD          | lasso   |         1 |       214 |          122 |   0.833 |       0.107 |        0.570 | JieZ_2017                                                                                                                                     |
| ACVD          | rf      |         1 |       214 |          122 |   0.833 |       0.107 |        0.589 | JieZ_2017                                                                                                                                     |
| cirrhosis     | lasso   |         1 |       121 |          113 |   0.937 |       0.106 |        0.868 | QinN_2014                                                                                                                                     |
| cirrhosis     | rf      |         1 |       121 |          113 |   0.940 |       0.106 |        0.851 | QinN_2014                                                                                                                                     |
| hypertension  | lasso   |         1 |        99 |           41 |   0.602 |       0.122 |        0.141 | LiJ_2017                                                                                                                                      |
| hypertension  | rf      |         1 |        99 |           41 |   0.574 |       0.122 |        0.182 | LiJ_2017                                                                                                                                      |
| schizophrenia | lasso   |         1 |        90 |           77 |   0.730 |       0.104 |        0.211 | ZhuF_2020                                                                                                                                     |
| schizophrenia | rf      |         1 |        90 |           77 |   0.778 |       0.104 |        0.444 | ZhuF_2020                                                                                                                                     |
| ME/CFS        | lasso   |         1 |        50 |           50 |   0.715 |       0.100 |        0.560 | NagySzakalD_2017                                                                                                                              |
| ME/CFS        | rf      |         1 |        50 |           50 |   0.802 |       0.100 |        0.580 | NagySzakalD_2017                                                                                                                              |
| migraine      | lasso   |         1 |        49 |          177 |   0.555 |       0.102 |        0.224 | XieH_2016                                                                                                                                     |
| migraine      | rf      |         1 |        49 |          177 |   0.622 |       0.102 |        0.122 | XieH_2016                                                                                                                                     |
| fatty_liver   | lasso   |         1 |        40 |           36 |   0.540 |       0.111 |        0.075 | LoombaR_2017                                                                                                                                  |
| fatty_liver   | rf      |         1 |        40 |           36 |   0.449 |       0.111 |        0.150 | LoombaR_2017                                                                                                                                  |

## Table S1b. The 36 strict healthy populations (n = people scored; a test skips its own training cohorts)

| study                 | country   | non_westernized   |   n_max |   tests_scored |
|:----------------------|:----------|:------------------|--------:|---------------:|
| AsnicarF_2021         | GBR       | False             |    1095 |             14 |
| Bengtsson-PalmeJ_2015 | SWE       | False             |      35 |             14 |
| BritoIL_2016          | FJI       | True              |     152 |             14 |
| DeFilippisF_2019      | ITA       | False             |      93 |             14 |
| DhakanDB_2019         | IND       | False             |      55 |             14 |
| GuptaA_2019           | IND       | False             |      29 |             13 |
| HMP_2012              | USA       | False             |      93 |             14 |
| HansenLBS_2018        | DNK       | False             |      57 |             14 |
| JieZ_2017             | CHN       | False             |     122 |             13 |
| KarlssonFH_2013       | SWE       | False             |      43 |             12 |
| KaurK_2020            | IND       | True              |      30 |             14 |
| KeohaneDM_2020        | IRL       | False             |     110 |             14 |
| LeChatelierE_2013     | DNK       | False             |     292 |             14 |
| LiJ_2017              | CHN       | False             |      41 |             13 |
| LifeLinesDeep_2016    | NLD       | False             |    1117 |             14 |
| LiuW_2016             | MNG       | True              |     110 |             14 |
| LokmerA_2019          | CMR       | True              |      56 |             14 |
| MehtaRS_2018          | USA       | False             |     308 |             14 |
| NagySzakalD_2017      | USA       | False             |      50 |             13 |
| NielsenHB_2014        | ESP       | False             |      59 |             13 |
| Obregon-TitoAJ_2015   | PER       | True              |      36 |             14 |
| PasolliE_2019         | MDG       | True              |     111 |             14 |
| QinJ_2012             | CHN       | False             |     173 |             13 |
| QinN_2014             | CHN       | False             |     113 |             13 |
| RampelliS_2015        | TZA       | True              |      33 |             14 |
| RubelMA_2020          | CMR       | True              |      76 |             14 |
| SchirmerM_2016        | NLD       | False             |     455 |             14 |
| SmitsSA_2017          | TZA       | True              |      31 |             14 |
| ThomasAM_2018b        | ITA       | False             |      28 |             13 |
| WirbelJ_2018          | DEU       | False             |      65 |             13 |
| XieH_2016             | GBR       | False             |     169 |             13 |
| YachidaS_2019         | JPN       | False             |     246 |             12 |
| YassourM_2016         | KOR       | False             |      20 |             14 |
| YeZ_2018              | CHN       | False             |      45 |             14 |
| ZeeviD_2015           | ISR       | False             |     900 |             14 |
| ZhuF_2020             | CHN       | False             |      77 |             13 |

## Table S2a. Between-population heterogeneity, strict set (DerSimonian–Laird on empirical logit FPR; oob = share of populations outside 0.05–0.15)

| test          | model   |   populations |   people |   pooled |   tau |    I2 |   Q_p |   pi_lo |   pi_hi |   oob |   fpr_min |   fpr_max |   auroc |
|:--------------|:--------|--------------:|---------:|---------:|------:|------:|------:|--------:|--------:|------:|----------:|----------:|--------:|
| ACVD          | lasso   |            35 |     6403 |    0.100 | 1.178 | 0.955 | 0.000 |   0.010 |   0.560 | 0.657 |     0.000 |     0.398 |   0.833 |
| ACVD          | rf      |            35 |     6403 |    0.089 | 1.307 | 0.960 | 0.000 |   0.007 |   0.594 | 0.657 |     0.000 |     0.532 |   0.833 |
| CAD           | lasso   |            36 |     6525 |    0.115 | 0.982 | 0.932 | 0.000 |   0.017 |   0.497 | 0.611 |     0.013 |     0.586 |   0.708 |
| CAD           | rf      |            36 |     6525 |    0.108 | 0.871 | 0.919 | 0.000 |   0.020 |   0.422 | 0.500 |     0.000 |     0.336 |   0.688 |
| CRC           | lasso   |            32 |     6157 |    0.058 | 0.723 | 0.804 | 0.000 |   0.013 |   0.218 | 0.594 |     0.000 |     0.321 |   0.753 |
| CRC           | rf      |            32 |     6157 |    0.050 | 0.553 | 0.705 | 0.000 |   0.016 |   0.144 | 0.594 |     0.000 |     0.131 |   0.759 |
| HF            | lasso   |            36 |     6525 |    0.194 | 0.825 | 0.933 | 0.000 |   0.042 |   0.569 | 0.694 |     0.000 |     0.679 |   0.721 |
| HF            | rf      |            36 |     6525 |    0.205 | 0.822 | 0.940 | 0.000 |   0.045 |   0.585 | 0.611 |     0.000 |     0.873 |   0.748 |
| IBD           | lasso   |            35 |     6466 |    0.187 | 1.202 | 0.963 | 0.000 |   0.019 |   0.733 | 0.571 |     0.000 |     0.759 |   0.796 |
| IBD           | rf      |            35 |     6466 |    0.132 | 1.440 | 0.963 | 0.000 |   0.008 |   0.750 | 0.771 |     0.000 |     0.862 |   0.690 |
| IGT           | lasso   |            35 |     6482 |    0.419 | 0.858 | 0.963 | 0.000 |   0.109 |   0.809 | 0.914 |     0.044 |     0.871 |   0.537 |
| IGT           | rf      |            35 |     6482 |    0.008 | 1.491 | 0.808 | 0.000 |   0.000 |   0.153 | 0.971 |     0.000 |     0.130 |   0.447 |
| ME/CFS        | lasso   |            35 |     6475 |    0.138 | 1.263 | 0.961 | 0.000 |   0.012 |   0.686 | 0.771 |     0.000 |     0.828 |   0.715 |
| ME/CFS        | rf      |            35 |     6475 |    0.161 | 0.944 | 0.940 | 0.000 |   0.026 |   0.574 | 0.629 |     0.000 |     0.828 |   0.802 |
| T2D           | lasso   |            34 |     6309 |    0.130 | 0.990 | 0.943 | 0.000 |   0.019 |   0.538 | 0.647 |     0.000 |     0.612 |   0.633 |
| T2D           | rf      |            34 |     6309 |    0.071 | 0.947 | 0.915 | 0.000 |   0.011 |   0.354 | 0.676 |     0.000 |     0.345 |   0.630 |
| adenoma       | lasso   |            35 |     6279 |    0.131 | 0.838 | 0.929 | 0.000 |   0.026 |   0.462 | 0.571 |     0.000 |     0.536 |   0.607 |
| adenoma       | rf      |            35 |     6279 |    0.022 | 1.072 | 0.764 | 0.000 |   0.002 |   0.172 | 0.886 |     0.000 |     0.182 |   0.444 |
| cirrhosis     | lasso   |            35 |     6412 |    0.124 | 1.193 | 0.951 | 0.000 |   0.012 |   0.624 | 0.600 |     0.000 |     0.571 |   0.937 |
| cirrhosis     | rf      |            35 |     6412 |    0.174 | 0.962 | 0.948 | 0.000 |   0.028 |   0.605 | 0.571 |     0.015 |     0.643 |   0.940 |
| fatty_liver   | lasso   |            36 |     6525 |    0.256 | 1.179 | 0.967 | 0.000 |   0.029 |   0.797 | 0.778 |     0.022 |     0.857 |   0.540 |
| fatty_liver   | rf      |            36 |     6525 |    0.063 | 1.079 | 0.910 | 0.000 |   0.007 |   0.387 | 0.833 |     0.000 |     0.351 |   0.449 |
| hypertension  | lasso   |            35 |     6484 |    0.137 | 0.570 | 0.871 | 0.000 |   0.046 |   0.342 | 0.657 |     0.000 |     0.581 |   0.602 |
| hypertension  | rf      |            35 |     6484 |    0.018 | 0.918 | 0.637 | 0.000 |   0.003 |   0.109 | 0.886 |     0.000 |     0.111 |   0.574 |
| migraine      | lasso   |            35 |     6356 |    0.090 | 1.128 | 0.943 | 0.000 |   0.010 |   0.506 | 0.714 |     0.000 |     0.533 |   0.555 |
| migraine      | rf      |            35 |     6356 |    0.082 | 0.838 | 0.897 | 0.000 |   0.016 |   0.337 | 0.629 |     0.000 |     0.313 |   0.622 |
| schizophrenia | lasso   |            35 |     6448 |    0.228 | 0.533 | 0.887 | 0.000 |   0.089 |   0.471 | 0.800 |     0.032 |     0.582 |   0.730 |
| schizophrenia | rf      |            35 |     6448 |    0.247 | 0.725 | 0.944 | 0.000 |   0.068 |   0.596 | 0.743 |     0.000 |     0.636 |   0.778 |

## Table S2b. Between-population heterogeneity, full set (DerSimonian–Laird on empirical logit FPR; oob = share of populations outside 0.05–0.15)

| test          | model   |   populations |   people |   pooled |   tau |    I2 |   Q_p |   pi_lo |   pi_hi |   oob |   fpr_min |   fpr_max |   auroc |
|:--------------|:--------|--------------:|---------:|---------:|------:|------:|------:|--------:|--------:|------:|----------:|----------:|--------:|
| ACVD          | lasso   |            54 |     8038 |    0.139 | 1.167 | 0.951 | 0.000 |   0.015 |   0.632 | 0.722 |     0.000 |     0.679 |   0.833 |
| ACVD          | rf      |            54 |     8038 |    0.115 | 1.270 | 0.953 | 0.000 |   0.010 |   0.631 | 0.685 |     0.000 |     0.711 |   0.833 |
| CAD           | lasso   |            54 |     7518 |    0.122 | 0.942 | 0.910 | 0.000 |   0.020 |   0.485 | 0.648 |     0.013 |     0.586 |   0.708 |
| CAD           | rf      |            54 |     7518 |    0.118 | 0.814 | 0.889 | 0.000 |   0.025 |   0.411 | 0.519 |     0.000 |     0.336 |   0.688 |
| CRC           | lasso   |            45 |     7508 |    0.066 | 1.029 | 0.891 | 0.000 |   0.009 |   0.366 | 0.667 |     0.000 |     0.556 |   0.753 |
| CRC           | rf      |            45 |     7508 |    0.057 | 0.996 | 0.879 | 0.000 |   0.008 |   0.318 | 0.644 |     0.000 |     0.867 |   0.759 |
| HF            | lasso   |            54 |     7518 |    0.205 | 0.805 | 0.915 | 0.000 |   0.048 |   0.569 | 0.759 |     0.000 |     0.679 |   0.721 |
| HF            | rf      |            54 |     7518 |    0.224 | 0.775 | 0.919 | 0.000 |   0.057 |   0.583 | 0.648 |     0.000 |     0.873 |   0.748 |
| IBD           | lasso   |            53 |     8076 |    0.204 | 1.104 | 0.952 | 0.000 |   0.027 |   0.707 | 0.623 |     0.000 |     0.759 |   0.796 |
| IBD           | rf      |            53 |     8076 |    0.144 | 1.336 | 0.954 | 0.000 |   0.011 |   0.717 | 0.660 |     0.000 |     0.862 |   0.690 |
| IGT           | lasso   |            53 |     7475 |    0.441 | 0.812 | 0.948 | 0.000 |   0.132 |   0.804 | 0.943 |     0.044 |     0.920 |   0.537 |
| IGT           | rf      |            53 |     7475 |    0.012 | 1.322 | 0.766 | 0.000 |   0.001 |   0.148 | 0.943 |     0.000 |     0.148 |   0.447 |
| ME/CFS        | lasso   |            54 |     8110 |    0.163 | 1.176 | 0.950 | 0.000 |   0.018 |   0.679 | 0.741 |     0.000 |     0.828 |   0.715 |
| ME/CFS        | rf      |            54 |     8110 |    0.197 | 0.980 | 0.937 | 0.000 |   0.032 |   0.642 | 0.704 |     0.000 |     0.867 |   0.802 |
| T2D           | lasso   |            52 |     7302 |    0.155 | 0.908 | 0.923 | 0.000 |   0.028 |   0.537 | 0.654 |     0.000 |     0.612 |   0.633 |
| T2D           | rf      |            52 |     7302 |    0.092 | 0.887 | 0.893 | 0.000 |   0.016 |   0.382 | 0.615 |     0.000 |     0.433 |   0.630 |
| adenoma       | lasso   |            50 |     7736 |    0.136 | 0.802 | 0.913 | 0.000 |   0.030 |   0.446 | 0.620 |     0.000 |     0.536 |   0.607 |
| adenoma       | rf      |            50 |     7736 |    0.022 | 1.014 | 0.712 | 0.000 |   0.003 |   0.154 | 0.860 |     0.000 |     0.182 |   0.444 |
| cirrhosis     | lasso   |            54 |     8047 |    0.130 | 1.069 | 0.932 | 0.000 |   0.017 |   0.567 | 0.574 |     0.000 |     0.571 |   0.937 |
| cirrhosis     | rf      |            54 |     8047 |    0.191 | 0.939 | 0.938 | 0.000 |   0.034 |   0.614 | 0.593 |     0.015 |     0.643 |   0.940 |
| fatty_liver   | lasso   |            54 |     8124 |    0.232 | 1.146 | 0.959 | 0.000 |   0.029 |   0.755 | 0.704 |     0.000 |     0.857 |   0.540 |
| fatty_liver   | rf      |            54 |     8124 |    0.061 | 1.052 | 0.885 | 0.000 |   0.008 |   0.356 | 0.796 |     0.000 |     0.391 |   0.449 |
| hypertension  | lasso   |            54 |     8119 |    0.148 | 0.614 | 0.868 | 0.000 |   0.047 |   0.376 | 0.648 |     0.000 |     0.600 |   0.602 |
| hypertension  | rf      |            54 |     8119 |    0.017 | 1.401 | 0.805 | 0.000 |   0.001 |   0.234 | 0.907 |     0.000 |     0.344 |   0.574 |
| migraine      | lasso   |            54 |     7983 |    0.106 | 1.011 | 0.923 | 0.000 |   0.015 |   0.481 | 0.704 |     0.000 |     0.533 |   0.555 |
| migraine      | rf      |            54 |     7983 |    0.104 | 0.789 | 0.879 | 0.000 |   0.023 |   0.366 | 0.667 |     0.000 |     0.410 |   0.622 |
| schizophrenia | lasso   |            54 |     8083 |    0.258 | 0.588 | 0.890 | 0.000 |   0.095 |   0.534 | 0.852 |     0.032 |     0.711 |   0.730 |
| schizophrenia | rf      |            54 |     8083 |    0.289 | 0.687 | 0.928 | 0.000 |   0.091 |   0.621 | 0.796 |     0.000 |     0.667 |   0.778 |

## Table S3. Crossed random-effects decomposition of logit FPR (plan v5 H2; residual = test–population pair + binomial noise)

| set    | model   |   var_test |   var_pop |   var_resid |   test_share |   pop_share |   units |   populations |   pair_share |
|:-------|:--------|-----------:|----------:|------------:|-------------:|------------:|--------:|--------------:|-------------:|
| strict | lasso   |      0.366 |     0.306 |       1.090 |        0.208 |       0.174 |     489 |            36 |        0.619 |
| strict | rf      |      1.185 |     0.195 |       1.217 |        0.456 |       0.075 |     489 |            36 |        0.469 |
| full   | lasso   |      0.329 |     0.274 |       1.058 |        0.198 |       0.165 |     739 |            55 |        0.637 |
| full   | rf      |      1.234 |     0.269 |       1.132 |        0.468 |       0.102 |     739 |            55 |        0.430 |

## Table S4. Taxon decomposition (LASSO, strict set): top-10 positive contributors to the score shift of each test's most over-flagged population (plan v5 H3)

| test          | study              |   fpr |   rank | taxon                                |      w |     dz |   contrib |
|:--------------|:-------------------|------:|-------:|:-------------------------------------|-------:|-------:|----------:|
| CRC           | LokmerA_2019       | 0.321 |      1 | s__Prevotella_sp_CAG_520             |  0.155 |  2.381 |     0.369 |
| CRC           | LokmerA_2019       | 0.321 |      2 | s__Streptococcus_salivarius          | -0.348 | -0.844 |     0.293 |
| CRC           | LokmerA_2019       | 0.321 |      3 | s__Veillonella_parvula               |  0.276 |  0.770 |     0.212 |
| CRC           | LokmerA_2019       | 0.321 |      4 | o__Aeromonadales                     |  0.038 |  3.854 |     0.148 |
| CRC           | LokmerA_2019       | 0.321 |      5 | g__Erysipelatoclostridium            | -0.139 | -0.928 |     0.129 |
| CRC           | LokmerA_2019       | 0.321 |      6 | g__Enterobacter                      |  0.080 |  1.344 |     0.107 |
| CRC           | LokmerA_2019       | 0.321 |      7 | s__Enterobacter_cloacae_complex      |  0.082 |  1.227 |     0.101 |
| CRC           | LokmerA_2019       | 0.321 |      8 | s__Ruminococcus_torques              |  0.127 |  0.778 |     0.099 |
| CRC           | LokmerA_2019       | 0.321 |      9 | s__Bacteroides_intestinalis          | -0.214 | -0.408 |     0.087 |
| CRC           | LokmerA_2019       | 0.321 |     10 | k__Archaea                           |  0.087 |  0.875 |     0.076 |
| adenoma       | LokmerA_2019       | 0.536 |      1 | g__Bifidobacterium                   | -0.260 | -1.316 |     0.342 |
| adenoma       | LokmerA_2019       | 0.536 |      2 | s__Enterobacter_cloacae_complex      |  0.166 |  1.529 |     0.254 |
| adenoma       | LokmerA_2019       | 0.536 |      3 | s__[Collinsella]_massiliensis        |  0.175 |  0.952 |     0.166 |
| adenoma       | LokmerA_2019       | 0.536 |      4 | s__Roseburia_sp_CAG_182              |  0.095 |  1.519 |     0.144 |
| adenoma       | LokmerA_2019       | 0.536 |      5 | s__Bacteroides_vulgatus              | -0.118 | -1.075 |     0.127 |
| adenoma       | LokmerA_2019       | 0.536 |      6 | s__Bacteroides_xylanisolvens         | -0.106 | -1.064 |     0.112 |
| adenoma       | LokmerA_2019       | 0.536 |      7 | f__Atopobiaceae                      |  0.121 |  0.894 |     0.108 |
| adenoma       | LokmerA_2019       | 0.536 |      8 | s__Phascolarctobacterium_faecium     | -0.170 | -0.633 |     0.108 |
| adenoma       | LokmerA_2019       | 0.536 |      9 | s__Ruminococcus_callidus             |  0.130 |  0.717 |     0.093 |
| adenoma       | LokmerA_2019       | 0.536 |     10 | s__Clostridium_bolteae               | -0.088 | -0.983 |     0.086 |
| IBD           | GuptaA_2019        | 0.759 |      1 | s__Gemmiger_formicilis               | -0.291 | -1.102 |     0.321 |
| IBD           | GuptaA_2019        | 0.759 |      2 | g__Asaccharobacter                   | -0.257 | -1.195 |     0.307 |
| IBD           | GuptaA_2019        | 0.759 |      3 | s__Ruminococcus_bromii               | -0.311 | -0.768 |     0.239 |
| IBD           | GuptaA_2019        | 0.759 |      4 | s__Asaccharobacter_celatus           | -0.194 | -1.195 |     0.232 |
| IBD           | GuptaA_2019        | 0.759 |      5 | g__Ruminococcus                      | -0.221 | -0.989 |     0.218 |
| IBD           | GuptaA_2019        | 0.759 |      6 | s__Ruminococcus_torques              | -0.127 | -1.423 |     0.180 |
| IBD           | GuptaA_2019        | 0.759 |      7 | s__Roseburia_sp_CAG_182              | -0.244 | -0.690 |     0.169 |
| IBD           | GuptaA_2019        | 0.759 |      8 | s__Escherichia_coli                  |  0.092 |  1.009 |     0.092 |
| IBD           | GuptaA_2019        | 0.759 |      9 | s__Alistipes_putredinis              | -0.097 | -0.899 |     0.087 |
| IBD           | GuptaA_2019        | 0.759 |     10 | k__Bacteria                          |  0.141 |  0.582 |     0.082 |
| T2D           | BritoIL_2016       | 0.612 |      1 | f__Enterobacteriaceae                |  0.291 |  1.114 |     0.324 |
| T2D           | BritoIL_2016       | 0.612 |      2 | s__Catenibacterium_mitsuokai         |  0.131 |  2.431 |     0.318 |
| T2D           | BritoIL_2016       | 0.612 |      3 | s__Anaerostipes_hadrus               | -0.215 | -1.292 |     0.278 |
| T2D           | BritoIL_2016       | 0.612 |      4 | s__[Collinsella]_massiliensis        |  0.098 |  2.654 |     0.261 |
| T2D           | BritoIL_2016       | 0.612 |      5 | g__Escherichia                       |  0.216 |  0.888 |     0.192 |
| T2D           | BritoIL_2016       | 0.612 |      6 | s__Aeriscardovia_aeriphila           |  0.110 |  1.571 |     0.173 |
| T2D           | BritoIL_2016       | 0.612 |      7 | s__Firmicutes_bacterium_CAG_170      |  0.140 |  0.980 |     0.137 |
| T2D           | BritoIL_2016       | 0.612 |      8 | g__Aeriscardovia                     |  0.086 |  1.571 |     0.135 |
| T2D           | BritoIL_2016       | 0.612 |      9 | c__Gammaproteobacteria               |  0.118 |  1.059 |     0.125 |
| T2D           | BritoIL_2016       | 0.612 |     10 | s__Prevotella_sp_CAG_520             |  0.053 |  2.184 |     0.115 |
| IGT           | SmitsSA_2017       | 0.871 |      1 | g__Parabacteroides                   | -0.094 | -4.130 |     0.388 |
| IGT           | SmitsSA_2017       | 0.871 |      2 | s__Bacteroides_uniformis             | -0.104 | -3.625 |     0.378 |
| IGT           | SmitsSA_2017       | 0.871 |      3 | s__Bacteroides_thetaiotaomicron      | -0.179 | -1.974 |     0.353 |
| IGT           | SmitsSA_2017       | 0.871 |      4 | f__Tannerellaceae                    | -0.073 | -4.130 |     0.302 |
| IGT           | SmitsSA_2017       | 0.871 |      5 | k__Bacteria                          | -0.034 | -7.893 |     0.272 |
| IGT           | SmitsSA_2017       | 0.871 |      6 | s__Alistipes_finegoldii              | -0.101 | -1.695 |     0.172 |
| IGT           | SmitsSA_2017       | 0.871 |      7 | s__Ruminococcus_gnavus               | -0.181 | -0.666 |     0.121 |
| IGT           | SmitsSA_2017       | 0.871 |      8 | s__Ruminococcus_bromii               |  0.160 |  0.569 |     0.091 |
| IGT           | SmitsSA_2017       | 0.871 |      9 | s__Bacteroides_dorei                 | -0.053 | -1.436 |     0.076 |
| IGT           | SmitsSA_2017       | 0.871 |     10 | s__Ruminococcus_lactaris             | -0.103 | -0.650 |     0.067 |
| CAD           | PasolliE_2019      | 0.586 |      1 | p__Proteobacteria                    |  0.258 |  1.547 |     0.399 |
| CAD           | PasolliE_2019      | 0.586 |      2 | s__Prevotella_sp_AM42_24             |  0.126 |  2.869 |     0.363 |
| CAD           | PasolliE_2019      | 0.586 |      3 | g__Flavonifractor                    | -0.205 | -1.687 |     0.345 |
| CAD           | PasolliE_2019      | 0.586 |      4 | s__Streptococcus_gordonii            |  0.136 |  1.879 |     0.256 |
| CAD           | PasolliE_2019      | 0.586 |      5 | f__Sutterellaceae                    | -0.170 | -1.392 |     0.237 |
| CAD           | PasolliE_2019      | 0.586 |      6 | s__Veillonella_sp_T11011_6           |  0.135 |  1.628 |     0.220 |
| CAD           | PasolliE_2019      | 0.586 |      7 | c__Coriobacteriia                    |  0.097 |  1.945 |     0.190 |
| CAD           | PasolliE_2019      | 0.586 |      8 | s__Streptococcus_thermophilus        | -0.212 | -0.884 |     0.188 |
| CAD           | PasolliE_2019      | 0.586 |      9 | s__Collinsella_stercoris             |  0.080 |  2.168 |     0.172 |
| CAD           | PasolliE_2019      | 0.586 |     10 | o__Proteobacteria_unclassified       | -0.190 | -0.872 |     0.166 |
| HF            | LokmerA_2019       | 0.679 |      1 | s__Bacteroides_ovatus                | -0.180 | -1.536 |     0.276 |
| HF            | LokmerA_2019       | 0.679 |      2 | s__Clostridium_sp_CAG_58             | -0.279 | -0.898 |     0.250 |
| HF            | LokmerA_2019       | 0.679 |      3 | s__Collinsella_stercoris             |  0.137 |  1.740 |     0.238 |
| HF            | LokmerA_2019       | 0.679 |      4 | s__Streptococcus_thermophilus        | -0.222 | -0.961 |     0.214 |
| HF            | LokmerA_2019       | 0.679 |      5 | s__Ruminococcus_gnavus               | -0.361 | -0.533 |     0.192 |
| HF            | LokmerA_2019       | 0.679 |      6 | s__Veillonella_sp_T11011_6           |  0.080 |  2.234 |     0.178 |
| HF            | LokmerA_2019       | 0.679 |      7 | o__Proteobacteria_unclassified       | -0.194 | -0.856 |     0.166 |
| HF            | LokmerA_2019       | 0.679 |      8 | g__Bacteroides                       | -0.037 | -3.823 |     0.143 |
| HF            | LokmerA_2019       | 0.679 |      9 | s__Bacteroides_vulgatus              | -0.083 | -1.646 |     0.136 |
| HF            | LokmerA_2019       | 0.679 |     10 | g__Fretibacterium                    |  0.052 |  2.603 |     0.135 |
| ACVD          | LifeLinesDeep_2016 | 0.398 |      1 | s__Bifidobacterium_pseudocatenulatum | -0.339 | -0.948 |     0.322 |
| ACVD          | LifeLinesDeep_2016 | 0.398 |      2 | c__Bacteroidia                       | -0.094 | -1.833 |     0.172 |
| ACVD          | LifeLinesDeep_2016 | 0.398 |      3 | s__Gemmiger_formicilis               |  0.160 |  1.004 |     0.160 |
| ACVD          | LifeLinesDeep_2016 | 0.398 |      4 | o__Bacteroidales                     | -0.072 | -1.833 |     0.132 |
| ACVD          | LifeLinesDeep_2016 | 0.398 |      5 | s__Actinomyces_graevenitzii          |  0.245 |  0.504 |     0.123 |
| ACVD          | LifeLinesDeep_2016 | 0.398 |      6 | s__Enorma_massiliensis               |  0.085 |  1.201 |     0.101 |
| ACVD          | LifeLinesDeep_2016 | 0.398 |      7 | p__Bacteroidetes                     | -0.053 | -1.833 |     0.098 |
| ACVD          | LifeLinesDeep_2016 | 0.398 |      8 | g__Lactobacillus                     |  0.300 |  0.322 |     0.097 |
| ACVD          | LifeLinesDeep_2016 | 0.398 |      9 | s__Eubacterium_eligens               | -0.141 | -0.540 |     0.076 |
| ACVD          | LifeLinesDeep_2016 | 0.398 |     10 | f__Akkermansiaceae                   |  0.064 |  0.958 |     0.061 |
| cirrhosis     | LokmerA_2019       | 0.571 |      1 | g__Veillonella                       |  1.184 |  0.515 |     0.610 |
| cirrhosis     | LokmerA_2019       | 0.571 |      2 | g__Bacteroides                       | -0.128 | -4.632 |     0.591 |
| cirrhosis     | LokmerA_2019       | 0.571 |      3 | s__Phascolarctobacterium_faecium     | -0.162 | -1.937 |     0.314 |
| cirrhosis     | LokmerA_2019       | 0.571 |      4 | s__Haemophilus_parainfluenzae        |  0.376 |  0.465 |     0.175 |
| cirrhosis     | LokmerA_2019       | 0.571 |      5 | f__Oxalobacteraceae                  | -0.138 | -0.639 |     0.088 |
| cirrhosis     | LokmerA_2019       | 0.571 |      6 | s__Eubacterium_sp_CAG_274            | -0.086 | -0.717 |     0.062 |
| cirrhosis     | LokmerA_2019       | 0.571 |      7 | s__Bacteroides_xylanisolvens         | -0.023 | -2.373 |     0.054 |
| cirrhosis     | LokmerA_2019       | 0.571 |      8 | s__Dialister_sp_CAG_357              | -0.062 | -0.828 |     0.051 |
| cirrhosis     | LokmerA_2019       | 0.571 |      9 | f__Bacteroidaceae                    | -0.009 | -4.632 |     0.041 |
| cirrhosis     | LokmerA_2019       | 0.571 |     10 | s__Parabacteroides_johnsonii         | -0.031 | -0.785 |     0.024 |
| hypertension  | SmitsSA_2017       | 0.581 |      1 | s__Eubacterium_hallii                |  0.063 |  4.361 |     0.273 |
| hypertension  | SmitsSA_2017       | 0.581 |      2 | g__Holdemania                        | -0.175 | -1.240 |     0.217 |
| hypertension  | SmitsSA_2017       | 0.581 |      3 | s__Bifidobacterium_longum            | -0.108 | -1.411 |     0.152 |
| hypertension  | SmitsSA_2017       | 0.581 |      4 | s__Bacteroides_intestinalis          | -0.155 | -0.950 |     0.147 |
| hypertension  | SmitsSA_2017       | 0.581 |      5 | s__Ruminococcaceae_bacterium_D5      | -0.048 | -0.660 |     0.032 |
| hypertension  | SmitsSA_2017       | 0.581 |      6 | g__Harryflintia                      | -0.033 | -0.592 |     0.019 |
| hypertension  | SmitsSA_2017       | 0.581 |      7 | s__Holdemania_filiformis             | -0.015 | -1.240 |     0.019 |
| hypertension  | SmitsSA_2017       | 0.581 |      8 | g__Roseburia                         | -0.137 | -0.132 |     0.018 |
| hypertension  | SmitsSA_2017       | 0.581 |      9 | s__Harryflintia_acetispora           | -0.004 | -0.592 |     0.003 |
| schizophrenia | LiuW_2016          | 0.582 |      1 | s__Bacteroides_vulgatus              | -0.213 | -1.498 |     0.319 |
| schizophrenia | LiuW_2016          | 0.582 |      2 | s__Eubacterium_sp_CAG_180            |  0.189 |  1.605 |     0.304 |
| schizophrenia | LiuW_2016          | 0.582 |      3 | g__Anaerostipes                      | -0.050 | -2.718 |     0.137 |
| schizophrenia | LiuW_2016          | 0.582 |      4 | c__Verrucomicrobiae                  |  0.250 |  0.476 |     0.119 |
| schizophrenia | LiuW_2016          | 0.582 |      5 | s__Eubacterium_siraeum               |  0.063 |  1.163 |     0.073 |
| schizophrenia | LiuW_2016          | 0.582 |      6 | o__Bifidobacteriales                 |  0.047 |  1.395 |     0.066 |
| schizophrenia | LiuW_2016          | 0.582 |      7 | s__Bacteroides_finegoldii            | -0.055 | -0.921 |     0.050 |
| schizophrenia | LiuW_2016          | 0.582 |      8 | s__Clostridium_innocuum              |  0.162 |  0.305 |     0.049 |
| schizophrenia | LiuW_2016          | 0.582 |      9 | s__Leuconostoc_gelidum               | -0.075 | -0.543 |     0.041 |
| schizophrenia | LiuW_2016          | 0.582 |     10 | g__Bacillus                          |  0.086 |  0.466 |     0.040 |
| ME/CFS        | GuptaA_2019        | 0.828 |      1 | s__Coprococcus_catus                 | -0.227 | -1.395 |     0.317 |
| ME/CFS        | GuptaA_2019        | 0.828 |      2 | s__Ruminococcus_torques              | -0.232 | -1.336 |     0.310 |
| ME/CFS        | GuptaA_2019        | 0.828 |      3 | s__Dorea_longicatena                 | -0.304 | -0.820 |     0.250 |
| ME/CFS        | GuptaA_2019        | 0.828 |      4 | s__Alistipes_putredinis              | -0.050 | -2.162 |     0.109 |
| ME/CFS        | GuptaA_2019        | 0.828 |      5 | s__Faecalibacterium_prausnitzii      | -0.066 | -0.879 |     0.058 |
| ME/CFS        | GuptaA_2019        | 0.828 |      6 | g__Parasutterella                    | -0.036 | -1.406 |     0.050 |
| ME/CFS        | GuptaA_2019        | 0.828 |      7 | s__Firmicutes_bacterium_CAG_95       | -0.075 | -0.492 |     0.037 |
| ME/CFS        | GuptaA_2019        | 0.828 |      8 | f__Tannerellaceae                    | -0.014 | -1.829 |     0.025 |
| ME/CFS        | GuptaA_2019        | 0.828 |      9 | s__Faecalitalea_cylindroides         | -0.048 | -0.517 |     0.025 |
| ME/CFS        | GuptaA_2019        | 0.828 |     10 | g__Faecalibacterium                  | -0.028 | -0.879 |     0.025 |
| migraine      | JieZ_2017          | 0.533 |      1 | s__Clostridium_sp_CAG_299            |  0.186 |  1.958 |     0.363 |
| migraine      | JieZ_2017          | 0.533 |      2 | f__Odoribacteraceae                  | -0.189 | -1.150 |     0.218 |
| migraine      | JieZ_2017          | 0.533 |      3 | s__Clostridium_sp_CAG_242            |  0.206 |  0.849 |     0.175 |
| migraine      | JieZ_2017          | 0.533 |      4 | s__Erysipelatoclostridium_ramosum    |  0.131 |  0.808 |     0.106 |
| migraine      | JieZ_2017          | 0.533 |      5 | s__Clostridium_bolteae_CAG_59        |  0.069 |  1.024 |     0.071 |
| migraine      | JieZ_2017          | 0.533 |      6 | g__Phascolarctobacterium             |  0.097 |  0.721 |     0.070 |
| migraine      | JieZ_2017          | 0.533 |      7 | s__Klebsiella_variicola              |  0.036 |  1.517 |     0.054 |
| migraine      | JieZ_2017          | 0.533 |      8 | g__Veillonella                       |  0.147 |  0.222 |     0.033 |
| migraine      | JieZ_2017          | 0.533 |      9 | s__Eubacteriaceae_bacterium_CHKCI005 | -0.067 | -0.473 |     0.032 |
| migraine      | JieZ_2017          | 0.533 |     10 | s__Veillonella_atypica               |  0.102 |  0.216 |     0.022 |
| fatty_liver   | LokmerA_2019       | 0.857 |      1 | g__Parasutterella                    | -0.143 | -0.929 |     0.133 |
| fatty_liver   | LokmerA_2019       | 0.857 |      2 | f__Prevotellaceae                    |  0.040 |  1.760 |     0.070 |
| fatty_liver   | LokmerA_2019       | 0.857 |      3 | s__Haemophilus_sp_HMSC71H05          |  0.031 |  0.764 |     0.024 |

## Table S5. Within-site burn-in (N = 100; accession order or covariate halves) vs training cut-off: mean |FPR − 0.10| per classifier (plan v5 H4)

| test          | model   |   evaluations |   populations |   training_cutoff |   burn_in |
|:--------------|:--------|--------------:|--------------:|------------------:|----------:|
| ACVD          | lasso   |            23 |            12 |             0.096 |     0.039 |
| ACVD          | rf      |            23 |            12 |             0.104 |     0.048 |
| CAD           | lasso   |            23 |            12 |             0.070 |     0.053 |
| CAD           | rf      |            23 |            12 |             0.078 |     0.057 |
| CRC           | lasso   |            21 |            12 |             0.062 |     0.039 |
| CRC           | rf      |            21 |            12 |             0.063 |     0.037 |
| HF            | lasso   |            23 |            12 |             0.076 |     0.039 |
| HF            | rf      |            23 |            12 |             0.093 |     0.040 |
| IBD           | lasso   |            24 |            13 |             0.116 |     0.027 |
| IBD           | rf      |            24 |            13 |             0.112 |     0.031 |
| IGT           | lasso   |            23 |            12 |             0.321 |     0.053 |
| IGT           | rf      |            23 |            12 |             0.083 |     0.056 |
| ME/CFS        | lasso   |            24 |            13 |             0.109 |     0.030 |
| ME/CFS        | rf      |            24 |            13 |             0.078 |     0.029 |
| T2D           | lasso   |            22 |            11 |             0.066 |     0.030 |
| T2D           | rf      |            22 |            11 |             0.064 |     0.037 |
| adenoma       | lasso   |            21 |            12 |             0.082 |     0.035 |
| adenoma       | rf      |            21 |            12 |             0.092 |     0.034 |
| cirrhosis     | lasso   |            24 |            13 |             0.109 |     0.035 |
| cirrhosis     | rf      |            24 |            13 |             0.107 |     0.042 |
| fatty_liver   | lasso   |            24 |            13 |             0.082 |     0.035 |
| fatty_liver   | rf      |            24 |            13 |             0.060 |     0.042 |
| hypertension  | lasso   |            24 |            13 |             0.063 |     0.031 |
| hypertension  | rf      |            24 |            13 |             0.092 |     0.036 |
| migraine      | lasso   |            23 |            12 |             0.106 |     0.025 |
| migraine      | rf      |            23 |            12 |             0.076 |     0.029 |
| schizophrenia | lasso   |            24 |            13 |             0.134 |     0.041 |
| schizophrenia | rf      |            24 |            13 |             0.230 |     0.040 |

## Table S6. Exploratory distance–FPR correlation (strict set) and its pre-registered replication (Addendum A, LASSO)

| test          |   rho_explore |   replication_pops |   rho_replication |
|:--------------|--------------:|-------------------:|------------------:|
| CRC           |         0.230 |                 13 |             0.033 |
| adenoma       |         0.380 |                 15 |             0.779 |
| IBD           |         0.450 |                 18 |             0.241 |
| T2D           |         0.700 |                 18 |             0.090 |
| IGT           |         0.720 |                 18 |             0.560 |
| CAD           |         0.210 |                 18 |             0.143 |
| HF            |         0.530 |                 18 |             0.198 |
| ACVD          |         0.370 |                 19 |             0.340 |
| cirrhosis     |         0.090 |                 19 |            -0.355 |
| hypertension  |         0.170 |                 19 |             0.268 |
| schizophrenia |         0.470 |                 19 |             0.444 |
| ME/CFS        |        -0.360 |                 19 |            -0.222 |
| migraine      |        -0.210 |                 19 |            -0.281 |
| fatty_liver   |         0.510 |                 18 |            -0.036 |

Summary: H5_lasso: INCONCLUSIVE; H6_lasso: INCONCLUSIVE; H5_rf: SUPPORTED; H6_rf: INCONCLUSIVE

## Table S7. Power of local verification (post hoc; observed FPR treated as true; exact one-sided binomial test of FPR ≤ 0.15 at 0.05)

|   n | model   |   k_crit |   units |   units_over015 |   mean_power_over015 |   units_over025 |   mean_power_over025 |   max_false_alarm_le015 |
|----:|:--------|---------:|--------:|----------------:|---------------------:|----------------:|---------------------:|------------------------:|
|  25 | lasso   |        8 |     489 |             218 |                0.498 |             127 |                0.771 |                   0.023 |
|  25 | rf      |        8 |     489 |             137 |                0.440 |              79 |                0.691 |                   0.024 |
|  50 | lasso   |       13 |     489 |             218 |                0.613 |             127 |                0.908 |                   0.026 |
|  50 | rf      |       13 |     489 |             137 |                0.568 |              79 |                0.864 |                   0.027 |
| 100 | lasso   |       22 |     489 |             218 |                0.718 |             127 |                0.982 |                   0.033 |
| 100 | rf      |       22 |     489 |             137 |                0.683 |              79 |                0.972 |                   0.034 |
| 200 | lasso   |       39 |     489 |             218 |                0.799 |             127 |                0.999 |                   0.039 |
| 200 | rf      |       39 |     489 |             137 |                0.768 |              79 |                0.999 |                   0.042 |

## Table S8. Burn-in planning table (exact Beta law; alpha = 0.10, pi_max = 0; PAC delta = 0.05). Output of the fprcal planning function

|       N |   expected_k |   expected_mean_fpr |   expected_q95_fpr |   expected_P(FPR>0.15) |   pac_k |   pac_mean_fpr |   pac_q95_fpr |   pac_P(FPR>0.15) |
|--------:|-------------:|--------------------:|-------------------:|-----------------------:|--------:|---------------:|--------------:|------------------:|
|  25.000 |       24.000 |               0.077 |              0.176 |                  0.093 |  26.000 |        nan     |       nan     |           nan     |
|  50.000 |       46.000 |               0.098 |              0.174 |                  0.112 |  49.000 |          0.039 |         0.091 |             0.003 |
| 100.000 |       91.000 |               0.099 |              0.152 |                  0.055 |  96.000 |          0.050 |         0.089 |             0.000 |
| 200.000 |      181.000 |               0.100 |              0.136 |                  0.015 | 188.000 |          0.065 |         0.095 |             0.000 |
| 400.000 |      361.000 |               0.100 |              0.125 |                  0.001 | 371.000 |          0.075 |         0.098 |             0.000 |
| 800.000 |      721.000 |               0.100 |              0.118 |                  0.000 | 735.000 |          0.082 |         0.099 |             0.000 |

## Tables S11–S25. Three-disease analysis (CRC, IBD and T2D): fixes that failed, cross-site burn-in, control augmentation, contaminated burn-in, Holm correction, duplicates

## Table S11. Healthy cohorts, recruitment context and LASSO FPR (strict set where included, otherwise full set)
| cohort                | country   | non_westernised   | split   |   n_full |   n_strict_people | strict_set                            |   FPR_CRC |   FPR_IBD |   FPR_T2D |
|:----------------------|:----------|:------------------|:--------|---------:|------------------:|:--------------------------------------|----------:|----------:|----------:|
| AsnicarF_2021         | GBR       | no                | LOCKED  |     1095 |              1095 | yes                                   |     0.041 |     0.030 |     0.021 |
| BackhedF_2015         | SWE       | no                | DEV     |       99 |                 5 | no: mothers (pregnancy/postpartum)    |     0.030 |     0.071 |     0.192 |
| Bengtsson-PalmeJ_2015 | SWE       | no                | LOCKED  |       35 |                35 | yes                                   |     0.000 |     0.029 |     0.000 |
| BritoIL_2016          | FJI       | yes               | DEV     |      152 |               152 | yes                                   |     0.105 |     0.092 |     0.612 |
| CosteaPI_2017         | KAZ       | no                | LOCKED  |      105 |               105 | no: longitudinal methods set          |     0.210 |     0.086 |     0.324 |
| DeFilippisF_2019      | ITA       | no                | DEV     |       93 |                93 | yes                                   |     0.065 |     0.032 |     0.075 |
| DhakanDB_2019         | IND       | no                | DEV     |       55 |                55 | yes                                   |     0.091 |     0.400 |     0.182 |
| FengQ_2015            | AUT       | no                | LOCKED  |       61 |                16 | no: comorbidity-enriched controls     |   nan     |     0.180 |     0.410 |
| FerrettiP_2018        | ITA       | no                | DEV     |       22 |                 0 | no: mothers                           |     0.182 |     0.045 |     0.227 |
| GuptaA_2019           | IND       | no                | LOCKED  |       29 |                29 | yes                                   |   nan     |     0.621 |     0.103 |
| HMP_2012              | USA       | no                | DEV     |       93 |                93 | yes                                   |     0.086 |     0.204 |     0.000 |
| HanniganGD_2017       | USA       | no                | DEV     |       28 |                28 | no: colonoscopy-referred              |   nan     |     0.179 |     0.179 |
| HansenLBS_2018        | DNK       | no                | DEV     |       57 |                57 | yes                                   |     0.018 |     0.088 |     0.070 |
| IjazUZ_2017           | GBR       | no                | LOCKED  |       25 |                14 | no: IBD kindred                       |     0.120 |   nan     |     0.080 |
| JieZ_2017             | CHN       | no                | DEV     |      122 |               122 | yes                                   |     0.098 |     0.344 |     0.148 |
| KarlssonFH_2013       | SWE       | no                | LOCKED  |       43 |                43 | yes                                   |     0.023 |     0.000 |   nan     |
| KaurK_2020            | IND       | yes               | LOCKED  |       30 |                30 | yes                                   |     0.000 |     0.067 |     0.267 |
| KeohaneDM_2020        | IRL       | no                | DEV     |      110 |               110 | yes                                   |     0.036 |     0.055 |     0.164 |
| LeChatelierE_2013     | DNK       | no                | DEV     |      292 |               292 | yes                                   |     0.031 |     0.062 |     0.103 |
| LiJ_2017              | CHN       | no                | LOCKED  |       41 |                41 | yes                                   |     0.024 |     0.341 |     0.024 |
| LifeLinesDeep_2016    | NLD       | no                | DEV     |     1117 |              1117 | yes                                   |     0.020 |     0.029 |     0.235 |
| LiuW_2016             | MNG       | yes               | DEV     |      110 |               110 | yes                                   |     0.045 |     0.073 |     0.182 |
| LokmerA_2019          | CMR       | yes               | LOCKED  |       56 |                56 | yes                                   |     0.321 |     0.232 |     0.589 |
| LoombaR_2017          | USA       | no                | LOCKED  |       36 |                 0 | no: fatty-liver cohort                |     0.083 |     0.333 |     0.250 |
| MehtaRS_2018          | USA       | no                | DEV     |      308 |               308 | yes                                   |     0.042 |     0.097 |     0.123 |
| MetaCardis_2020_a     | FRA       | no                | LOCKED  |      642 |               136 | no: metabolic-disease-enriched        |     0.039 |     0.097 |   nan     |
| NagySzakalD_2017      | USA       | no                | LOCKED  |       50 |                50 | yes                                   |     0.040 |     0.060 |     0.080 |
| NielsenHB_2014        | ESP       | no                | DEV     |       59 |                59 | yes                                   |     0.068 |   nan     |     0.102 |
| Obregon-TitoAJ_2015   | PER       | yes               | LOCKED  |       36 |                36 | yes                                   |     0.083 |     0.111 |     0.306 |
| PasolliE_2019         | MDG       | yes               | DEV     |      111 |               111 | yes                                   |     0.144 |     0.180 |     0.523 |
| QinJ_2012             | CHN       | no                | DEV     |      173 |               173 | yes                                   |     0.058 |     0.405 |   nan     |
| QinN_2014             | CHN       | no                | DEV     |      113 |               113 | yes                                   |     0.018 |     0.239 |     0.009 |
| RampelliS_2015        | TZA       | yes               | DEV     |       33 |                33 | yes                                   |     0.091 |     0.061 |     0.212 |
| RaymondF_2016         | CAN       | no                | LOCKED  |       24 |                24 | no: antibiotic trial                  |     0.208 |     0.042 |     0.042 |
| RubelMA_2020          | CMR       | yes               | DEV     |       76 |                76 | yes                                   |     0.026 |     0.145 |     0.132 |
| SchirmerM_2016        | NLD       | no                | LOCKED  |      455 |               455 | yes                                   |     0.004 |     0.053 |     0.092 |
| ShaoY_2019            | GBR       | no                | LOCKED  |      174 |                 0 | no: mothers                           |     0.046 |     0.098 |     0.109 |
| SmitsSA_2017          | TZA       | yes               | DEV     |       31 |                31 | yes                                   |     0.129 |     0.000 |     0.097 |
| TettAJ_2019_a         | TZA       | yes               | LOCKED  |       36 |                 6 | no: mothers                           |     0.000 |     0.167 |     0.139 |
| TettAJ_2019_b         | GHA       | yes               | LOCKED  |       23 |                 0 | no: mothers                           |     0.000 |     0.174 |     0.217 |
| TettAJ_2019_c         | ETH       | yes               | LOCKED  |       24 |                 0 | no: mothers                           |     0.042 |     0.000 |     0.042 |
| ThomasAM_2018a        | ITA       | no                | LOCKED  |       23 |                13 | no: colonoscopy-referred, comorbidity |   nan     |     0.261 |     0.217 |
| ThomasAM_2018b        | ITA       | no                | DEV     |       28 |                28 | yes                                   |   nan     |     0.143 |     0.250 |
| VincentC_2016         | CAN       | no                | DEV     |       90 |                22 | no: hospital in-patients              |     0.556 |     0.844 |     0.289 |
| VogtmannE_2016        | USA       | no                | LOCKED  |       52 |                52 | no: colonoscopy-referred              |   nan     |     0.154 |     0.135 |
| WirbelJ_2018          | DEU       | no                | DEV     |       65 |                65 | yes                                   |   nan     |     0.046 |     0.031 |
| XieH_2016             | GBR       | no                | LOCKED  |      177 |               169 | yes                                   |     0.083 |     0.041 |     0.160 |
| YachidaS_2019         | JPN       | no                | LOCKED  |      251 |               246 | yes                                   |   nan     |     0.467 |     0.122 |
| YassourM_2016         | KOR       | no                | LOCKED  |       20 |                20 | yes                                   |     0.100 |     0.100 |     0.200 |
| YassourM_2018         | FIN       | no                | DEV     |       43 |                 0 | no: mothers                           |     0.023 |     0.093 |     0.070 |
| YeZ_2018              | CHN       | no                | DEV     |       45 |                45 | yes                                   |     0.044 |     0.267 |     0.022 |
| YuJ_2015              | CHN       | no                | LOCKED  |       54 |                38 | no: comorbidity-enriched controls     |   nan     |     0.241 |     0.296 |
| ZeeviD_2015           | ISR       | no                | LOCKED  |      900 |               900 | yes                                   |     0.040 |     0.049 |     0.070 |
| ZellerG_2014          | FRA       | no                | LOCKED  |       61 |                61 | no: colonoscopy-referred              |   nan     |     0.131 |     0.344 |
| ZhuF_2020             | CHN       | no                | LOCKED  |       77 |                77 | yes                                   |     0.013 |     0.208 |     0.000 |

## Table S12. Between-population heterogeneity (DerSimonian–Laird on logit FPR)
pi_lo/pi_hi: 95% prediction interval; oob_obs/oob_exp: share of populations outside 0.05–0.15 observed / expected under perfect calibration; *_folds: pooled FPR scored with fold models.
| strict   | disease   | model   |   populations |   people |   pooled |   tau |    I2 |   pi_lo |   pi_hi |   p10 |   p90 |   n100_pops |   n100_min |   n100_max |   oob_obs |   oob_exp |   pooled_raw |   pooled_raw_folds |
|:---------|:----------|:--------|--------------:|---------:|---------:|------:|------:|--------:|--------:|------:|------:|------------:|-----------:|-----------:|----------:|----------:|-------------:|-------------------:|
| True     | CRC       | lasso   |            32 |     6157 |    0.058 | 0.723 | 0.804 |   0.013 |   0.218 | 0.013 | 0.105 |          14 |      0.004 |      0.144 |     0.594 |     0.148 |        0.044 |              0.037 |
| True     | CRC       | rf      |            32 |     6157 |    0.050 | 0.553 | 0.705 |   0.016 |   0.144 | 0.000 | 0.106 |          14 |      0.007 |      0.131 |     0.594 |     0.148 |        0.044 |              0.040 |
| True     | IBD       | lasso   |            35 |     6466 |    0.122 | 1.215 | 0.953 |   0.011 |   0.631 | 0.029 | 0.378 |          15 |      0.029 |      0.467 |     0.600 |     0.157 |        0.100 |              0.086 |
| True     | IBD       | rf      |            35 |     6466 |    0.086 | 1.436 | 0.953 |   0.005 |   0.647 | 0.003 | 0.350 |          15 |      0.006 |      0.358 |     0.886 |     0.157 |        0.075 |              0.070 |
| True     | T2D       | lasso   |            34 |     6309 |    0.131 | 0.998 | 0.944 |   0.019 |   0.543 | 0.012 | 0.294 |          14 |      0.009 |      0.612 |     0.618 |     0.157 |        0.134 |              0.097 |
| True     | T2D       | rf      |            34 |     6309 |    0.061 | 1.007 | 0.911 |   0.008 |   0.343 | 0.016 | 0.166 |          14 |      0.017 |      0.282 |     0.676 |     0.157 |        0.076 |              0.052 |
| False    | CRC       | lasso   |            45 |     7508 |    0.066 | 1.029 | 0.891 |   0.009 |   0.366 | 0.008 | 0.167 |          17 |      0.004 |      0.210 |     0.667 |     0.187 |        0.053 |              0.046 |
| False    | CRC       | rf      |            45 |     7508 |    0.057 | 0.996 | 0.879 |   0.008 |   0.318 | 0.000 | 0.116 |          17 |      0.007 |      0.131 |     0.644 |     0.187 |        0.056 |              0.050 |
| False    | IBD       | lasso   |            53 |     8076 |    0.135 | 1.165 | 0.943 |   0.014 |   0.624 | 0.031 | 0.344 |          18 |      0.029 |      0.470 |     0.623 |     0.196 |        0.111 |              0.098 |
| False    | IBD       | rf      |            53 |     8076 |    0.095 | 1.354 | 0.944 |   0.007 |   0.622 | 0.007 | 0.334 |          18 |      0.006 |      0.358 |     0.679 |     0.196 |        0.083 |              0.078 |
| False    | T2D       | lasso   |            52 |     7302 |    0.154 | 0.912 | 0.923 |   0.028 |   0.536 | 0.022 | 0.322 |          16 |      0.009 |      0.612 |     0.654 |     0.206 |        0.145 |              0.110 |
| False    | T2D       | rf      |            52 |     7302 |    0.078 | 0.960 | 0.893 |   0.012 |   0.372 | 0.017 | 0.205 |          16 |      0.017 |      0.282 |     0.635 |     0.206 |        0.084 |              0.061 |

## Table S13. Every fix attempt and variant tried (ledger)
| id   | date       | idea                                                                                                                           | data                         | outcome                                                                                                |
|:-----|:-----------|:-------------------------------------------------------------------------------------------------------------------------------|:-----------------------------|:-------------------------------------------------------------------------------------------------------|
| 10   | 2026-11-23 | Healthy-population FPR atlas (62 cohorts; 3 tests x 2 models)                                                                  | DEV                          | KEPT (core finding)                                                                                    |
| 11   | 2026-11-23 | Shared over-flagging propensity across tests                                                                                   | DEV                          | FALSIFIED (reported: drift is test x population specific)                                              |
| 12   | 2026-11-23 | Non-westernised populations over-flagged (CRC)                                                                                 | DEV                          | FALSIFIED as pre-stated; T2D noted post hoc                                                            |
| 13   | 2026-11-23 | Individual covariates explain cohort effect                                                                                    | DEV                          | CONFIRMED: cohort effect not explained by age/sex/BMI/depth/diversity                                  |
| 14   | 2026-11-23 | Healthy-context residual threshold (score minus prediction from k healthy PCs)                                                 | DEV                          | FALSIFIED                                                                                              |
| 15   | 2026-11-23 | Large pooled healthy reference threshold                                                                                       | DEV                          | FALSIFIED                                                                                              |
| 16   | 2026-11-23 | Composition-matched reference (k nearest populations by CLR-PCA centroid)                                                      | DEV                          | FALSIFIED                                                                                              |
| 17   | 2026-11-23 | Label-free burn-in self-calibration with contamination bound + exact sample-size law                                           | DEV                          | NEXT                                                                                                   |
| 18   | 2026-11-23 | (post hoc; after prior-art check) Control augmentation (Wirbel 2021 Genome Biol): add DEV healthy cohorts as training controls | DEV                          | FAILS to restore per-population FPR; strongest foil for the paper                                      |
| v4-1 | 2026-11-24 | ALIGN: label-free ComBat-style feature alignment on burn-in N=100                                                              | ALL (pre-stated P5)          | better than SRC (-35 to -47%) but worse than BURN 7/7 locked; see Table S10 for Holm over 34 tests     |
| v4-2 | 2026-11-24 | Control augmentation re-run on de-duplicated data                                                                              | LOCKED (post hoc comparator) | no overall gain (0.078 vs 0.087; P=0.58); helps IBD; harms CRC LASSO & T2D RF                          |
| v4-3 | 2026-11-24 | BURN under within-site non-random splits (H-NX1)                                                                               | ALL (pre-stated P4)          | 48% error reduction (threshold 50%) -> NOT SUPPORTED as stated; covariate/accession ok; sub-site fails |
| v4-4 | 2026-11-24 | BURN from neighbouring cohort same country (H-NX2)                                                                             | ALL (pre-stated P4)          | fails as predicted (P(FPR>.15)=0.30) -> SUPPORTED                                                      |
| v4-5 | 2026-11-24 | Country-matched external reference (A5 as specified)                                                                           | ALL                          | 22-58% of populations in band vs 100% for local controls                                               |

## Table S14. Burn-in evaluation summary (unit-weighted means; populations = distinct populations)
mad = mean |FPR − 0.10|; p15 = P(FPR > 0.15).
| key                              |   mad |   p15 |   fpr |   pops |   units |
|:---------------------------------|------:|------:|------:|-------:|--------:|
| random/locked_full/N25/SRC       | 0.084 | 0.236 | 0.114 |     15 |      78 |
| random/locked_full/N25/ATLAS     | 0.102 | 0.371 | 0.156 |     15 |      78 |
| random/locked_full/N25/BURN      | 0.054 | 0.120 | 0.077 |     15 |      78 |
| random/locked_full/N25/BURN-PAC  | 0.100 | 0.000 | 0.000 |     15 |      78 |
| random/locked_full/N50/SRC       | 0.071 | 0.130 | 0.086 |      9 |      50 |
| random/locked_full/N50/ATLAS     | 0.079 | 0.257 | 0.120 |      9 |      50 |
| random/locked_full/N50/BURN      | 0.039 | 0.127 | 0.097 |      9 |      50 |
| random/locked_full/N50/BURN-PAC  | 0.064 | 0.006 | 0.039 |      9 |      50 |
| random/locked_full/N100/SRC      | 0.063 | 0.080 | 0.079 |      7 |      38 |
| random/locked_full/N100/ATLAS    | 0.068 | 0.202 | 0.112 |      7 |      38 |
| random/locked_full/N100/BURN     | 0.029 | 0.085 | 0.099 |      7 |      38 |
| random/locked_full/N100/BURN-PAC | 0.053 | 0.004 | 0.049 |      7 |      38 |
| random/locked_full/N100/ALIGN    | 0.041 | 0.026 | 0.070 |      7 |      38 |
| random/locked_full/N200/SRC      | 0.075 | 0.103 | 0.077 |      5 |      26 |
| random/locked_full/N200/ATLAS    | 0.075 | 0.144 | 0.106 |      5 |      26 |
| random/locked_full/N200/BURN     | 0.023 | 0.049 | 0.100 |      5 |      26 |
| random/locked_full/N200/BURN-PAC | 0.037 | 0.005 | 0.065 |      5 |      26 |
| random/all_strict/N25/SRC        | 0.088 | 0.223 | 0.107 |     26 |     148 |
| random/all_strict/N25/ATLAS      | 0.093 | 0.259 | 0.121 |     26 |     148 |
| random/all_strict/N25/BURN       | 0.054 | 0.116 | 0.077 |     26 |     148 |
| random/all_strict/N25/BURN-PAC   | 0.100 | 0.000 | 0.000 |     26 |     148 |
| random/all_strict/N50/SRC        | 0.082 | 0.203 | 0.100 |     19 |     110 |
| random/all_strict/N50/ATLAS      | 0.084 | 0.248 | 0.109 |     19 |     110 |
| random/all_strict/N50/BURN       | 0.042 | 0.150 | 0.098 |     19 |     110 |
| random/all_strict/N50/BURN-PAC   | 0.064 | 0.011 | 0.040 |     19 |     110 |
| random/all_strict/N100/SRC       | 0.085 | 0.182 | 0.104 |     11 |      62 |
| random/all_strict/N100/ATLAS     | 0.091 | 0.251 | 0.116 |     11 |      62 |
| random/all_strict/N100/BURN      | 0.033 | 0.111 | 0.099 |     11 |      62 |
| random/all_strict/N100/BURN-PAC  | 0.054 | 0.008 | 0.050 |     11 |      62 |
| random/all_strict/N100/ALIGN     | 0.045 | 0.036 | 0.068 |     11 |      62 |
| random/all_strict/N200/SRC       | 0.076 | 0.121 | 0.072 |      7 |      40 |
| random/all_strict/N200/ATLAS     | 0.079 | 0.119 | 0.082 |      7 |      40 |
| random/all_strict/N200/BURN      | 0.024 | 0.058 | 0.100 |      7 |      40 |
| random/all_strict/N200/BURN-PAC  | 0.038 | 0.005 | 0.065 |      7 |      40 |
| random/all_full/N25/SRC          | 0.098 | 0.257 | 0.127 |     35 |     192 |
| random/all_full/N25/ATLAS        | 0.105 | 0.305 | 0.145 |     35 |     192 |
| random/all_full/N25/BURN         | 0.054 | 0.117 | 0.077 |     35 |     192 |
| random/all_full/N25/BURN-PAC     | 0.100 | 0.000 | 0.000 |     35 |     192 |
| random/all_full/N50/SRC          | 0.095 | 0.226 | 0.121 |     24 |     138 |
| random/all_full/N50/ATLAS        | 0.099 | 0.276 | 0.134 |     24 |     138 |
| random/all_full/N50/BURN         | 0.042 | 0.150 | 0.098 |     24 |     138 |
| random/all_full/N50/BURN-PAC     | 0.064 | 0.011 | 0.039 |     24 |     138 |
| random/all_full/N100/SRC         | 0.078 | 0.158 | 0.100 |     13 |      72 |
| random/all_full/N100/ATLAS       | 0.082 | 0.233 | 0.116 |     13 |      72 |
| random/all_full/N100/BURN        | 0.033 | 0.106 | 0.099 |     13 |      72 |
| random/all_full/N100/BURN-PAC    | 0.054 | 0.008 | 0.049 |     13 |      72 |
| random/all_full/N100/ALIGN       | 0.044 | 0.035 | 0.069 |     13 |      72 |
| random/all_full/N200/SRC         | 0.073 | 0.110 | 0.072 |      8 |      44 |
| random/all_full/N200/ATLAS       | 0.072 | 0.108 | 0.084 |      8 |      44 |
| random/all_full/N200/BURN        | 0.024 | 0.055 | 0.100 |      8 |      44 |
| random/all_full/N200/BURN-PAC    | 0.038 | 0.004 | 0.065 |      8 |      44 |
| stress/covariate/N50/SRC         | 0.082 | 0.153 | 0.099 |     11 |     202 |
| stress/covariate/N50/BURN        | 0.041 | 0.165 | 0.103 |     11 |     202 |
| stress/covariate/N50/BURN-PAC    | 0.062 | 0.010 | 0.041 |     11 |     202 |
| stress/covariate/N100/SRC        | 0.079 | 0.135 | 0.080 |      7 |     126 |
| stress/covariate/N100/BURN       | 0.033 | 0.135 | 0.106 |      7 |     126 |
| stress/covariate/N100/BURN-PAC   | 0.048 | 0.005 | 0.055 |      7 |     126 |
| stress/subsite/N50/SRC           | 0.067 | 0.104 | 0.074 |      4 |      48 |
| stress/subsite/N50/BURN          | 0.069 | 0.273 | 0.112 |      4 |      48 |
| stress/subsite/N50/BURN-PAC      | 0.069 | 0.048 | 0.048 |      4 |      48 |
| stress/subsite/N100/SRC          | 0.057 | 0.067 | 0.055 |      2 |      30 |
| stress/subsite/N100/BURN         | 0.078 | 0.366 | 0.132 |      2 |      30 |
| stress/subsite/N100/BURN-PAC     | 0.061 | 0.102 | 0.072 |      2 |      30 |
| stress/accession/N50/SRC         | 0.099 | 0.225 | 0.123 |     24 |     138 |
| stress/accession/N50/BURN        | 0.049 | 0.181 | 0.101 |     24 |     138 |
| stress/accession/N50/BURN-PAC    | 0.065 | 0.022 | 0.041 |     24 |     138 |
| stress/accession/N100/SRC        | 0.077 | 0.167 | 0.099 |     13 |      72 |
| stress/accession/N100/BURN       | 0.034 | 0.111 | 0.093 |     13 |      72 |
| stress/accession/N100/BURN-PAC   | 0.060 | 0.028 | 0.045 |     13 |      72 |
| stress/neighbour/N50/SRC         | 0.094 | 0.302 | 0.119 |     10 |      96 |
| stress/neighbour/N50/BURN        | 0.100 | 0.358 | 0.133 |     10 |      96 |
| stress/neighbour/N50/BURN-PAC    | 0.079 | 0.164 | 0.069 |     10 |      96 |
| stress/neighbour/N100/SRC        | 0.096 | 0.311 | 0.114 |      9 |      74 |
| stress/neighbour/N100/BURN       | 0.081 | 0.295 | 0.108 |      9 |      74 |
| stress/neighbour/N100/BURN-PAC   | 0.070 | 0.113 | 0.060 |      9 |      74 |
| stress/NX1_pooled/N50/SRC        | 0.087 | 0.173 | 0.104 |     24 |     388 |
| stress/NX1_pooled/N50/BURN       | 0.047 | 0.184 | 0.103 |     24 |     388 |
| stress/NX1_pooled/N50/BURN-PAC   | 0.064 | 0.019 | 0.042 |     24 |     388 |
| stress/NX1_pooled/N100/SRC       | 0.075 | 0.136 | 0.082 |     13 |     228 |
| stress/NX1_pooled/N100/BURN      | 0.039 | 0.158 | 0.105 |     13 |     228 |
| stress/NX1_pooled/N100/BURN-PAC  | 0.054 | 0.025 | 0.054 |     13 |     228 |

## Table S15. Covariate models (as specified: age, sex, BMI, log depth; extended: + Shannon, richness — deviation)
| strict   | disease   | model   |   people |   pops_used |   pops_available |   icc_raw |   icc_spec |   between_var_change_spec |   icc_ext |   between_var_change_ext |
|:---------|:----------|:--------|---------:|------------:|-----------------:|----------:|-----------:|--------------------------:|----------:|-------------------------:|
| True     | CRC       | lasso   |     5210 |          24 |               32 |     0.177 |      0.177 |                    -0.004 |     0.202 |                    0.146 |
| True     | CRC       | rf      |     5210 |          24 |               32 |     0.182 |      0.147 |                    -0.244 |     0.234 |                    0.200 |
| True     | IBD       | lasso   |     5517 |          27 |               35 |     0.325 |      0.326 |                     0.001 |     0.229 |                   -0.495 |
| True     | IBD       | rf      |     5517 |          27 |               35 |     0.486 |      0.494 |                     0.029 |     0.404 |                   -0.393 |
| True     | T2D       | lasso   |     5360 |          26 |               34 |     0.248 |      0.299 |                     0.280 |     0.312 |                    0.351 |
| True     | T2D       | rf      |     5360 |          26 |               34 |     0.245 |      0.263 |                     0.097 |     0.274 |                    0.144 |
| False    | CRC       | lasso   |     5793 |          28 |               45 |     0.134 |      0.167 |                     0.283 |     0.210 |                    0.668 |
| False    | CRC       | rf      |     5793 |          28 |               45 |     0.206 |      0.183 |                    -0.151 |     0.279 |                    0.318 |
| False    | IBD       | lasso   |     6380 |          37 |               53 |     0.256 |      0.265 |                     0.035 |     0.200 |                   -0.413 |
| False    | IBD       | rf      |     6380 |          37 |               53 |     0.410 |      0.427 |                     0.058 |     0.346 |                   -0.370 |
| False    | T2D       | lasso   |     5774 |          35 |               52 |     0.232 |      0.265 |                     0.178 |     0.276 |                    0.232 |
| False    | T2D       | rf      |     5774 |          35 |               52 |     0.232 |      0.244 |                     0.066 |     0.253 |                    0.096 |

## Table S16. Control augmentation (locked populations, de-duplicated)
| disease   | model   | aug   |   populations |   mean_abs_err |   max_fpr |
|:----------|:--------|:------|--------------:|---------------:|----------:|
| CRC       | lasso   | False |            22 |          0.073 |     0.321 |
| CRC       | lasso   | True  |            22 |          0.081 |     0.361 |
| CRC       | rf      | False |            22 |          0.065 |     0.167 |
| CRC       | rf      | True  |            22 |          0.072 |     0.222 |
| IBD       | lasso   | False |            28 |          0.103 |     0.621 |
| IBD       | lasso   | True  |            28 |          0.067 |     0.280 |
| IBD       | rf      | False |            28 |          0.103 |     0.759 |
| IBD       | rf      | True  |            28 |          0.064 |     0.333 |
| T2D       | lasso   | False |            27 |          0.113 |     0.589 |
| T2D       | lasso   | True  |            27 |          0.082 |     0.382 |
| T2D       | rf      | False |            27 |          0.059 |     0.262 |
| T2D       | rf      | True  |            27 |          0.101 |     0.398 |

## Table S17. Cross-cohort duplicates (log-profile r > 0.99)
| sa              | sb            |   pairs |   removed |   min_r |
|:----------------|:--------------|--------:|----------:|--------:|
| DhakanDB_2019   | GuptaA_2019   |      60 |        60 |   0.991 |
| JieZ_2017       | QinJ_2012     |      97 |        97 |   0.997 |
| ThomasAM_2019_c | YachidaS_2019 |      80 |        80 |   0.999 |

## Table S18. Taxon decomposition (LASSO, strict set): top contributors in the three most over-flagged populations per test
| disease   | study         |   rank | taxon                            |      w |     dz |   contrib | oral   |
|:----------|:--------------|-------:|:---------------------------------|-------:|-------:|----------:|:-------|
| CRC       | LokmerA_2019  |      1 | s__Prevotella_sp_CAG_520         |  0.155 |  2.381 |     0.369 | False  |
| CRC       | LokmerA_2019  |      2 | s__Streptococcus_salivarius      | -0.348 | -0.844 |     0.293 | True   |
| CRC       | LokmerA_2019  |      3 | s__Veillonella_parvula           |  0.276 |  0.770 |     0.212 | True   |
| CRC       | LokmerA_2019  |      4 | o__Aeromonadales                 |  0.038 |  3.854 |     0.148 | False  |
| CRC       | LokmerA_2019  |      5 | g__Erysipelatoclostridium        | -0.139 | -0.928 |     0.129 | False  |
| CRC       | LokmerA_2019  |      6 | g__Enterobacter                  |  0.080 |  1.344 |     0.107 | False  |
| CRC       | LokmerA_2019  |      7 | s__Enterobacter_cloacae_complex  |  0.082 |  1.227 |     0.101 | False  |
| CRC       | LokmerA_2019  |      8 | s__Ruminococcus_torques          |  0.127 |  0.778 |     0.099 | False  |
| CRC       | PasolliE_2019 |      1 | s__Prevotella_sp_CAG_520         |  0.155 |  1.330 |     0.206 | False  |
| CRC       | PasolliE_2019 |      2 | s__Veillonella_parvula           |  0.276 |  0.623 |     0.172 | True   |
| CRC       | PasolliE_2019 |      3 | g__Erysipelatoclostridium        | -0.139 | -0.948 |     0.132 | False  |
| CRC       | PasolliE_2019 |      4 | o__Aeromonadales                 |  0.038 |  3.190 |     0.123 | False  |
| CRC       | PasolliE_2019 |      5 | s__Ruminococcus_torques          |  0.127 |  0.733 |     0.093 | False  |
| CRC       | PasolliE_2019 |      6 | s__Bacteroides_intestinalis      | -0.214 | -0.431 |     0.093 | False  |
| CRC       | PasolliE_2019 |      7 | s__Streptococcus_salivarius      | -0.348 | -0.245 |     0.085 | True   |
| CRC       | PasolliE_2019 |      8 | k__Archaea                       |  0.087 |  0.971 |     0.085 | False  |
| CRC       | SmitsSA_2017  |      1 | s__Prevotella_sp_CAG_520         |  0.155 |  2.107 |     0.327 | False  |
| CRC       | SmitsSA_2017  |      2 | k__Archaea                       |  0.087 |  2.186 |     0.190 | False  |
| CRC       | SmitsSA_2017  |      3 | s__Streptococcus_salivarius      | -0.348 | -0.523 |     0.182 | True   |
| CRC       | SmitsSA_2017  |      4 | s__Ruminococcus_torques          |  0.127 |  1.219 |     0.155 | False  |
| CRC       | SmitsSA_2017  |      5 | g__Erysipelatoclostridium        | -0.139 | -1.058 |     0.147 | False  |
| CRC       | SmitsSA_2017  |      6 | p__Euryarchaeota                 |  0.060 |  2.186 |     0.131 | False  |
| CRC       | SmitsSA_2017  |      7 | s__Bacteroides_intestinalis      | -0.214 | -0.446 |     0.096 | False  |
| CRC       | SmitsSA_2017  |      8 | s__Coprococcus_catus             |  0.077 |  1.118 |     0.086 | False  |
| IBD       | GuptaA_2019   |      1 | s__Gemmiger_formicilis           | -0.357 | -1.072 |     0.383 | False  |
| IBD       | GuptaA_2019   |      2 | s__Asaccharobacter_celatus       | -0.284 | -1.136 |     0.322 | False  |
| IBD       | GuptaA_2019   |      3 | s__Ruminococcus_torques          | -0.156 | -1.432 |     0.223 | False  |
| IBD       | GuptaA_2019   |      4 | s__Roseburia_sp_CAG_182          | -0.268 | -0.653 |     0.175 | False  |
| IBD       | GuptaA_2019   |      5 | s__Ruminococcus_bromii           | -0.244 | -0.665 |     0.162 | False  |
| IBD       | GuptaA_2019   |      6 | g__Ruthenibacterium              | -0.086 | -1.453 |     0.126 | False  |
| IBD       | GuptaA_2019   |      7 | s__Alistipes_putredinis          | -0.120 | -0.867 |     0.104 | False  |
| IBD       | GuptaA_2019   |      8 | g__Ruminococcus                  | -0.111 | -0.911 |     0.101 | False  |
| IBD       | YachidaS_2019 |      1 | s__Asaccharobacter_celatus       | -0.284 | -0.660 |     0.187 | False  |
| IBD       | YachidaS_2019 |      2 | s__Roseburia_sp_CAG_182          | -0.268 | -0.694 |     0.186 | False  |
| IBD       | YachidaS_2019 |      3 | s__Gemmiger_formicilis           | -0.357 | -0.504 |     0.180 | False  |
| IBD       | YachidaS_2019 |      4 | s__Ruminococcus_torques          | -0.156 | -1.019 |     0.159 | False  |
| IBD       | YachidaS_2019 |      5 | s__Eubacterium_sulci             |  0.112 |  1.403 |     0.157 | False  |
| IBD       | YachidaS_2019 |      6 | s__Ruminococcus_bromii           | -0.244 | -0.490 |     0.120 | False  |
| IBD       | YachidaS_2019 |      7 | k__Bacteria                      |  0.159 |  0.541 |     0.086 | False  |
| IBD       | YachidaS_2019 |      8 | s__Clostridium_sp_CAG_242        |  0.115 |  0.621 |     0.072 | False  |
| IBD       | QinJ_2012     |      1 | s__Asaccharobacter_celatus       | -0.284 | -0.887 |     0.252 | False  |
| IBD       | QinJ_2012     |      2 | s__Gemmiger_formicilis           | -0.357 | -0.475 |     0.170 | False  |
| IBD       | QinJ_2012     |      3 | s__Phascolarctobacterium_faecium |  0.119 |  1.301 |     0.155 | False  |
| IBD       | QinJ_2012     |      4 | s__Roseburia_sp_CAG_182          | -0.268 | -0.572 |     0.153 | False  |
| IBD       | QinJ_2012     |      5 | s__Ruminococcus_torques          | -0.156 | -0.698 |     0.109 | False  |
| IBD       | QinJ_2012     |      6 | k__Bacteria                      |  0.159 |  0.539 |     0.086 | False  |
| IBD       | QinJ_2012     |      7 | s__Ruminococcus_bromii           | -0.244 | -0.291 |     0.071 | False  |
| IBD       | QinJ_2012     |      8 | g__Ruminococcus                  | -0.111 | -0.410 |     0.045 | False  |
| T2D       | BritoIL_2016  |      1 | f__Enterobacteriaceae            |  0.285 |  1.111 |     0.317 | False  |
| T2D       | BritoIL_2016  |      2 | s__Catenibacterium_mitsuokai     |  0.129 |  2.432 |     0.315 | False  |
| T2D       | BritoIL_2016  |      3 | s__Anaerostipes_hadrus           | -0.218 | -1.294 |     0.282 | False  |
| T2D       | BritoIL_2016  |      4 | s__[Collinsella]_massiliensis    |  0.100 |  2.655 |     0.265 | False  |
| T2D       | BritoIL_2016  |      5 | g__Escherichia                   |  0.215 |  0.885 |     0.190 | False  |
| T2D       | BritoIL_2016  |      6 | s__Aeriscardovia_aeriphila       |  0.104 |  1.571 |     0.163 | False  |
| T2D       | BritoIL_2016  |      7 | g__Aeriscardovia                 |  0.092 |  1.571 |     0.144 | False  |
| T2D       | BritoIL_2016  |      8 | s__Firmicutes_bacterium_CAG_170  |  0.140 |  0.981 |     0.137 | False  |
| T2D       | LokmerA_2019  |      1 | f__Enterobacteriaceae            |  0.285 |  1.460 |     0.416 | False  |
| T2D       | LokmerA_2019  |      2 | g__Escherichia                   |  0.215 |  1.358 |     0.292 | False  |
| T2D       | LokmerA_2019  |      3 | s__Catenibacterium_mitsuokai     |  0.129 |  1.838 |     0.238 | False  |
| T2D       | LokmerA_2019  |      4 | s__[Collinsella]_massiliensis    |  0.100 |  2.097 |     0.209 | False  |
| T2D       | LokmerA_2019  |      5 | c__Gammaproteobacteria           |  0.126 |  1.431 |     0.181 | False  |
| T2D       | LokmerA_2019  |      6 | s__Firmicutes_bacterium_CAG_170  |  0.140 |  1.077 |     0.151 | False  |
| T2D       | LokmerA_2019  |      7 | s__Anaerostipes_hadrus           | -0.218 | -0.587 |     0.128 | False  |
| T2D       | LokmerA_2019  |      8 | s__Parabacteroides_merdae        | -0.088 | -1.383 |     0.122 | False  |
| T2D       | PasolliE_2019 |      1 | f__Enterobacteriaceae            |  0.285 |  1.557 |     0.443 | False  |
| T2D       | PasolliE_2019 |      2 | g__Escherichia                   |  0.215 |  1.642 |     0.352 | False  |
| T2D       | PasolliE_2019 |      3 | s__Anaerostipes_hadrus           | -0.218 | -1.144 |     0.249 | False  |
| T2D       | PasolliE_2019 |      4 | s__[Collinsella]_massiliensis    |  0.100 |  2.217 |     0.221 | False  |
| T2D       | PasolliE_2019 |      5 | s__Catenibacterium_mitsuokai     |  0.129 |  1.499 |     0.194 | False  |
| T2D       | PasolliE_2019 |      6 | c__Gammaproteobacteria           |  0.126 |  1.537 |     0.194 | False  |
| T2D       | PasolliE_2019 |      7 | s__Streptococcus_gordonii        |  0.130 |  1.216 |     0.157 | True   |
| T2D       | PasolliE_2019 |      8 | s__Streptococcus_anginosus_group |  0.130 |  1.149 |     0.149 | True   |

Population-level shifts and oral-taxa share:
| disease   | study                 |   fpr |   shift |   pos_shift |   oral_contrib |   oral_share_of_positive |
|:----------|:----------------------|------:|--------:|------------:|---------------:|-------------------------:|
| CRC       | LokmerA_2019          | 0.321 |   1.421 |       2.928 |          0.462 |                    0.227 |
| CRC       | PasolliE_2019         | 0.144 |   0.788 |       2.411 |          0.161 |                    0.176 |
| CRC       | SmitsSA_2017          | 0.129 |   0.780 |       2.866 |         -0.098 |                    0.131 |
| CRC       | BritoIL_2016          | 0.105 |   0.873 |       2.565 |         -0.123 |                    0.045 |
| CRC       | YassourM_2016         | 0.100 |   0.327 |       1.353 |          0.087 |                    0.184 |
| CRC       | JieZ_2017             | 0.098 |   0.261 |       1.196 |          0.012 |                    0.176 |
| CRC       | RampelliS_2015        | 0.091 |   0.672 |       2.313 |         -0.017 |                    0.183 |
| CRC       | DhakanDB_2019         | 0.091 |   0.366 |       2.155 |          0.133 |                    0.241 |
| CRC       | HMP_2012              | 0.086 |   0.554 |       1.648 |          0.319 |                    0.395 |
| CRC       | Obregon-TitoAJ_2015   | 0.083 |   0.779 |       1.802 |          0.032 |                    0.157 |
| CRC       | XieH_2016             | 0.083 |   0.425 |       1.500 |          0.089 |                    0.181 |
| CRC       | NielsenHB_2014        | 0.068 |   0.097 |       1.088 |         -0.027 |                    0.182 |
| CRC       | DeFilippisF_2019      | 0.065 |   0.104 |       1.282 |          0.031 |                    0.252 |
| CRC       | QinJ_2012             | 0.058 |   0.163 |       1.160 |          0.040 |                    0.200 |
| CRC       | LiuW_2016             | 0.045 |   0.340 |       1.956 |          0.112 |                    0.214 |
| CRC       | YeZ_2018              | 0.044 |   0.508 |       2.178 |          0.193 |                    0.306 |
| CRC       | MehtaRS_2018          | 0.042 |   0.091 |       1.190 |         -0.034 |                    0.298 |
| CRC       | AsnicarF_2021         | 0.041 |  -0.067 |       1.165 |         -0.117 |                    0.196 |
| CRC       | ZeeviD_2015           | 0.040 |  -0.091 |       1.187 |         -0.052 |                    0.246 |
| CRC       | NagySzakalD_2017      | 0.040 |   0.335 |       1.500 |          0.121 |                    0.307 |
| CRC       | KeohaneDM_2020        | 0.036 |   0.218 |       1.756 |         -0.092 |                    0.177 |
| CRC       | LeChatelierE_2013     | 0.031 |   0.069 |       1.449 |          0.055 |                    0.228 |
| CRC       | RubelMA_2020          | 0.026 |   0.259 |       1.865 |          0.047 |                    0.198 |
| CRC       | LiJ_2017              | 0.024 |   0.202 |       1.924 |          0.324 |                    0.373 |
| CRC       | KarlssonFH_2013       | 0.023 |   0.110 |       1.557 |         -0.130 |                    0.114 |
| CRC       | LifeLinesDeep_2016    | 0.020 |  -0.460 |       1.461 |         -0.339 |                    0.129 |
| CRC       | QinN_2014             | 0.018 |  -0.043 |       1.376 |         -0.063 |                    0.163 |
| CRC       | HansenLBS_2018        | 0.018 |   0.177 |       1.343 |         -0.030 |                    0.099 |
| CRC       | ZhuF_2020             | 0.013 |  -0.201 |       1.359 |          0.059 |                    0.269 |
| CRC       | SchirmerM_2016        | 0.004 |  -0.509 |       1.129 |         -0.324 |                    0.125 |
| CRC       | KaurK_2020            | 0.000 |  -0.389 |       1.834 |         -0.207 |                    0.135 |
| CRC       | Bengtsson-PalmeJ_2015 | 0.000 |   0.317 |       1.601 |          0.139 |                    0.310 |
| IBD       | GuptaA_2019           | 0.621 |   1.541 |       1.990 |         -0.008 |                    0.000 |
| IBD       | YachidaS_2019         | 0.467 |   1.598 |       1.683 |          0.035 |                    0.021 |
| IBD       | QinJ_2012             | 0.405 |   1.335 |       1.475 |          0.019 |                    0.013 |
| IBD       | DhakanDB_2019         | 0.400 |   1.269 |       1.623 |         -0.008 |                    0.000 |
| IBD       | JieZ_2017             | 0.344 |   1.140 |       1.336 |          0.034 |                    0.025 |
| IBD       | LiJ_2017              | 0.341 |   1.194 |       1.471 |         -0.008 |                    0.000 |
| IBD       | YeZ_2018              | 0.267 |   1.186 |       1.583 |         -0.006 |                    0.000 |
| IBD       | QinN_2014             | 0.239 |   1.002 |       1.241 |          0.001 |                    0.002 |
| IBD       | LokmerA_2019          | 0.232 |   0.924 |       1.546 |          0.002 |                    0.004 |
| IBD       | ZhuF_2020             | 0.208 |   0.867 |       1.129 |          0.002 |                    0.004 |
| IBD       | HMP_2012              | 0.204 |   0.966 |       1.134 |         -0.000 |                    0.002 |
| IBD       | PasolliE_2019         | 0.180 |   0.748 |       1.554 |          0.006 |                    0.006 |
| IBD       | RubelMA_2020          | 0.145 |   0.663 |       1.282 |          0.009 |                    0.008 |
| IBD       | ThomasAM_2018b        | 0.143 |   0.440 |       0.719 |         -0.008 |                    0.000 |
| IBD       | Obregon-TitoAJ_2015   | 0.111 |   0.369 |       0.814 |         -0.003 |                    0.002 |
| IBD       | YassourM_2016         | 0.100 |   0.204 |       0.662 |          0.028 |                    0.048 |
| IBD       | MehtaRS_2018          | 0.097 |   0.377 |       0.649 |          0.002 |                    0.006 |
| IBD       | BritoIL_2016          | 0.092 |   0.721 |       1.379 |          0.008 |                    0.005 |
| IBD       | HansenLBS_2018        | 0.088 |  -0.053 |       0.419 |          0.005 |                    0.017 |
| IBD       | LiuW_2016             | 0.073 |   0.523 |       1.161 |         -0.008 |                    0.000 |
| IBD       | KaurK_2020            | 0.067 |   0.659 |       1.217 |         -0.008 |                    0.000 |
| IBD       | LeChatelierE_2013     | 0.062 |   0.119 |       0.603 |         -0.004 |                    0.002 |
| IBD       | RampelliS_2015        | 0.061 |   0.644 |       1.155 |         -0.008 |                    0.000 |
| IBD       | NagySzakalD_2017      | 0.060 |   0.383 |       0.592 |         -0.008 |                    0.000 |
| IBD       | KeohaneDM_2020        | 0.055 |   0.364 |       0.798 |          0.001 |                    0.005 |
| IBD       | SchirmerM_2016        | 0.053 |  -0.094 |       0.454 |         -0.004 |                    0.004 |
| IBD       | ZeeviD_2015           | 0.049 |   0.109 |       0.426 |          0.003 |                    0.010 |
| IBD       | WirbelJ_2018          | 0.046 |   0.086 |       0.436 |         -0.008 |                    0.000 |
| IBD       | XieH_2016             | 0.041 |  -0.239 |       0.213 |          0.010 |                    0.046 |
| IBD       | DeFilippisF_2019      | 0.032 |   0.026 |       0.545 |         -0.002 |                    0.004 |
| IBD       | AsnicarF_2021         | 0.030 |  -0.248 |       0.217 |         -0.002 |                    0.012 |
| IBD       | LifeLinesDeep_2016    | 0.029 |  -0.195 |       0.495 |         -0.002 |                    0.008 |
| IBD       | Bengtsson-PalmeJ_2015 | 0.029 |   0.053 |       0.568 |         -0.006 |                    0.001 |
| IBD       | KarlssonFH_2013       | 0.000 |  -0.939 |       0.252 |         -0.005 |                    0.000 |
| IBD       | SmitsSA_2017          | 0.000 |   0.205 |       1.419 |         -0.008 |                    0.000 |
| T2D       | BritoIL_2016          | 0.612 |   2.249 |       4.458 |          0.222 |                    0.072 |
| T2D       | LokmerA_2019          | 0.589 |   1.986 |       4.287 |          0.174 |                    0.069 |
| T2D       | PasolliE_2019         | 0.523 |   2.036 |       4.431 |          0.357 |                    0.104 |
| T2D       | Obregon-TitoAJ_2015   | 0.306 |   1.192 |       2.620 |          0.029 |                    0.044 |
| T2D       | KaurK_2020            | 0.267 |   1.308 |       3.122 |          0.066 |                    0.034 |
| T2D       | ThomasAM_2018b        | 0.250 |   0.990 |       2.504 |          0.261 |                    0.232 |
| T2D       | LifeLinesDeep_2016    | 0.235 |   0.967 |       3.236 |          0.161 |                    0.077 |
| T2D       | RampelliS_2015        | 0.212 |   1.055 |       2.694 |          0.091 |                    0.046 |
| T2D       | YassourM_2016         | 0.200 |   0.628 |       2.755 |          0.190 |                    0.104 |
| T2D       | DhakanDB_2019         | 0.182 |   1.132 |       3.173 |          0.025 |                    0.048 |
| T2D       | LiuW_2016             | 0.182 |   1.085 |       3.226 |          0.110 |                    0.055 |
| T2D       | KeohaneDM_2020        | 0.164 |   0.781 |       2.455 |          0.178 |                    0.081 |
| T2D       | XieH_2016             | 0.160 |   0.389 |       1.924 |          0.167 |                    0.104 |
| T2D       | JieZ_2017             | 0.148 |   0.957 |       2.477 |          0.223 |                    0.164 |
| T2D       | RubelMA_2020          | 0.132 |   0.801 |       2.822 |          0.141 |                    0.057 |
| T2D       | MehtaRS_2018          | 0.123 |   0.356 |       1.409 |          0.106 |                    0.092 |
| T2D       | YachidaS_2019         | 0.122 |   0.836 |       2.237 |          0.249 |                    0.227 |
| T2D       | GuptaA_2019           | 0.103 |   1.248 |       3.705 |          0.050 |                    0.055 |
| T2D       | LeChatelierE_2013     | 0.103 |   0.424 |       1.620 |          0.035 |                    0.037 |
| T2D       | NielsenHB_2014        | 0.102 |   0.007 |       1.514 |          0.095 |                    0.121 |
| T2D       | SmitsSA_2017          | 0.097 |  -0.312 |       3.462 |          0.060 |                    0.043 |
| T2D       | SchirmerM_2016        | 0.092 |   0.407 |       2.287 |          0.034 |                    0.036 |
| T2D       | NagySzakalD_2017      | 0.080 |   0.018 |       1.016 |         -0.007 |                    0.075 |
| T2D       | DeFilippisF_2019      | 0.075 |   0.140 |       1.212 |          0.072 |                    0.103 |
| T2D       | HansenLBS_2018        | 0.070 |   0.014 |       1.945 |         -0.017 |                    0.097 |
| T2D       | ZeeviD_2015           | 0.070 |   0.095 |       1.305 |          0.063 |                    0.074 |
| T2D       | WirbelJ_2018          | 0.031 |  -0.063 |       1.050 |          0.026 |                    0.103 |
| T2D       | LiJ_2017              | 0.024 |   0.230 |       2.215 |         -0.102 |                    0.031 |
| T2D       | YeZ_2018              | 0.022 |  -0.078 |       2.269 |         -0.066 |                    0.033 |
| T2D       | AsnicarF_2021         | 0.021 |  -0.357 |       1.003 |          0.043 |                    0.058 |
| T2D       | QinN_2014             | 0.009 |   0.016 |       1.469 |          0.004 |                    0.045 |
| T2D       | Bengtsson-PalmeJ_2015 | 0.000 |  -0.576 |       0.851 |         -0.045 |                    0.135 |
| T2D       | HMP_2012              | 0.000 |  -0.246 |       1.493 |         -0.090 |                    0.033 |
| T2D       | ZhuF_2020             | 0.000 |  -0.230 |       1.648 |         -0.099 |                    0.016 |

## Table S19. Pre-specified atlas hypotheses A1–A3, A5 (atlas plan), de-duplicated data
| strict   | model   | test                              |   value |       p | n        |      lo |      hi |
|:---------|:--------|:----------------------------------|--------:|--------:|:---------|--------:|--------:|
| True     | lasso   | A1_CRC_chi2                       | 319.662 |   0.000 | 32       | nan     | nan     |
| True     | lasso   | A2_rho_CRC_IBD                    |   0.257 | nan     | 31       |  -0.116 |   0.571 |
| True     | lasso   | A2_rho_CRC_T2D                    |   0.499 | nan     | 30       |   0.110 |   0.787 |
| True     | lasso   | A3_CRC_nonwest_minus_west         |   0.051 |   0.016 | 9 vs 23  | nan     | nan     |
| True     | lasso   | A3_IBD_nonwest_minus_west_posthoc |  -0.000 |   0.560 | 9 vs 26  | nan     | nan     |
| True     | lasso   | A3_T2D_nonwest_minus_west_posthoc |   0.174 |   0.000 | 9 vs 25  | nan     | nan     |
| True     | lasso   | A5_CRC_local100_inband_share      |   1.000 | nan     | 10       | nan     | nan     |
| True     | lasso   | A5_CRC_country_ref_inband_share   |   0.522 | nan     | 23       | nan     | nan     |
| True     | lasso   | A5_IBD_local100_inband_share      |   1.000 | nan     | 11       | nan     | nan     |
| True     | lasso   | A5_IBD_country_ref_inband_share   |   0.346 | nan     | 26       | nan     | nan     |
| True     | lasso   | A5_T2D_local100_inband_share      |   1.000 | nan     | 10       | nan     | nan     |
| True     | lasso   | A5_T2D_country_ref_inband_share   |   0.217 | nan     | 23       | nan     | nan     |
| True     | rf      | A1_CRC_chi2                       | 275.242 |   0.000 | 32       | nan     | nan     |
| True     | rf      | A2_rho_CRC_IBD                    |   0.288 | nan     | 31       |  -0.119 |   0.662 |
| True     | rf      | A2_rho_CRC_T2D                    |  -0.179 | nan     | 30       |  -0.564 |   0.228 |
| True     | rf      | A3_CRC_nonwest_minus_west         |  -0.005 |   0.707 | 9 vs 23  | nan     | nan     |
| True     | rf      | A3_IBD_nonwest_minus_west_posthoc |   0.016 |   0.668 | 9 vs 26  | nan     | nan     |
| True     | rf      | A3_T2D_nonwest_minus_west_posthoc |  -0.010 |   0.370 | 9 vs 25  | nan     | nan     |
| True     | rf      | A5_CRC_local100_inband_share      |   1.000 | nan     | 10       | nan     | nan     |
| True     | rf      | A5_CRC_country_ref_inband_share   |   0.261 | nan     | 23       | nan     | nan     |
| True     | rf      | A5_IBD_local100_inband_share      |   1.000 | nan     | 11       | nan     | nan     |
| True     | rf      | A5_IBD_country_ref_inband_share   |   0.577 | nan     | 26       | nan     | nan     |
| True     | rf      | A5_T2D_local100_inband_share      |   1.000 | nan     | 10       | nan     | nan     |
| True     | rf      | A5_T2D_country_ref_inband_share   |   0.261 | nan     | 23       | nan     | nan     |
| False    | lasso   | A1_CRC_chi2                       | 593.938 |   0.000 | 45       | nan     | nan     |
| False    | lasso   | A2_rho_CRC_IBD                    |   0.150 | nan     | 43       |  -0.159 |   0.441 |
| False    | lasso   | A2_rho_CRC_T2D                    |   0.407 | nan     | 42       |   0.083 |   0.678 |
| False    | lasso   | A3_CRC_nonwest_minus_west         |   0.022 |   0.379 | 12 vs 33 | nan     | nan     |
| False    | lasso   | A3_IBD_nonwest_minus_west_posthoc |   0.004 |   0.775 | 12 vs 41 | nan     | nan     |
| False    | lasso   | A3_T2D_nonwest_minus_west_posthoc |   0.098 |   0.009 | 12 vs 40 | nan     | nan     |
| False    | lasso   | A5_CRC_local100_inband_share      |   1.000 | nan     | 12       | nan     | nan     |
| False    | lasso   | A5_CRC_country_ref_inband_share   |   0.469 | nan     | 32       | nan     | nan     |
| False    | lasso   | A5_IBD_local100_inband_share      |   1.000 | nan     | 13       | nan     | nan     |
| False    | lasso   | A5_IBD_country_ref_inband_share   |   0.385 | nan     | 39       | nan     | nan     |
| False    | lasso   | A5_T2D_local100_inband_share      |   1.000 | nan     | 11       | nan     | nan     |
| False    | lasso   | A5_T2D_country_ref_inband_share   |   0.250 | nan     | 36       | nan     | nan     |
| False    | rf      | A1_CRC_chi2                       | 918.825 |   0.000 | 45       | nan     | nan     |
| False    | rf      | A2_rho_CRC_IBD                    |   0.280 | nan     | 43       |  -0.071 |   0.573 |
| False    | rf      | A2_rho_CRC_T2D                    |   0.165 | nan     | 42       |  -0.180 |   0.470 |
| False    | rf      | A3_CRC_nonwest_minus_west         |  -0.021 |   0.961 | 12 vs 33 | nan     | nan     |
| False    | rf      | A3_IBD_nonwest_minus_west_posthoc |   0.008 |   0.649 | 12 vs 41 | nan     | nan     |
| False    | rf      | A3_T2D_nonwest_minus_west_posthoc |  -0.028 |   0.822 | 12 vs 40 | nan     | nan     |
| False    | rf      | A5_CRC_local100_inband_share      |   1.000 | nan     | 12       | nan     | nan     |
| False    | rf      | A5_CRC_country_ref_inband_share   |   0.219 | nan     | 32       | nan     | nan     |
| False    | rf      | A5_IBD_local100_inband_share      |   1.000 | nan     | 13       | nan     | nan     |
| False    | rf      | A5_IBD_country_ref_inband_share   |   0.513 | nan     | 39       | nan     | nan     |
| False    | rf      | A5_T2D_local100_inband_share      |   1.000 | nan     | 11       | nan     | nan     |
| False    | rf      | A5_T2D_country_ref_inband_share   |   0.250 | nan     | 36       | nan     | nan     |

## Table S20. Holm correction over all 34 population-level P values computed in this analysis and its post hoc checks (reported or not)
| test                                                    |     p |   holm |
|:--------------------------------------------------------|------:|-------:|
| stress/NX1_pooled/N50/BURN_minus_SRC_mad                | 0.000 |  0.005 |
| strict:lasso:A3_T2D_nonwest_minus_west_posthoc          | 0.000 |  0.010 |
| random/all_full/N100/BURN_minus_SRC_mad                 | 0.000 |  0.016 |
| stress/accession/N50/BURN_minus_SRC_mad                 | 0.000 |  0.016 |
| stress/accession/N100/BURN_minus_SRC_mad                | 0.001 |  0.022 |
| random/all_full/N100/BURN_minus_ALIGN_mad               | 0.001 |  0.022 |
| within-site N100 (post hoc)                             | 0.001 |  0.022 |
| random/all_strict/N100/BURN_minus_SRC_mad               | 0.001 |  0.026 |
| random/all_strict/N100/ALIGN_minus_SRC_mad              | 0.001 |  0.026 |
| random/all_full/N100/ALIGN_minus_SRC_mad                | 0.002 |  0.043 |
| stress/NX1_pooled/N100/BURN_minus_SRC_mad               | 0.002 |  0.059 |
| stress/covariate/N50/BURN_minus_SRC_mad                 | 0.003 |  0.067 |
| random/all_strict/N100/BURN_minus_ALIGN_mad             | 0.003 |  0.067 |
| A5 local vs country reference (post hoc, by population) | 0.008 |  0.164 |
| full:lasso:A3_T2D_nonwest_minus_west_posthoc            | 0.009 |  0.179 |
| random/locked_full/N100/BURN_minus_ALIGN_mad            | 0.016 |  0.297 |
| stress/covariate/N100/BURN_minus_SRC_mad                | 0.016 |  0.297 |
| strict:lasso:A3_CRC_nonwest_minus_west                  | 0.016 |  0.297 |
| random/locked_full/N100/BURN_minus_SRC_mad              | 0.031 |  0.500 |
| h2h:burn_vs_aug_N50                                     | 0.055 |  0.820 |
| random/locked_full/N100/ALIGN_minus_SRC_mad             | 0.078 |  1.000 |
| h2h:burn_vs_aug_N100                                    | 0.219 |  1.000 |
| strict:rf:A3_T2D_nonwest_minus_west_posthoc             | 0.370 |  1.000 |
| full:lasso:A3_CRC_nonwest_minus_west                    | 0.379 |  1.000 |
| strict:lasso:A3_IBD_nonwest_minus_west_posthoc          | 0.560 |  1.000 |
| stress/neighbour/N100/BURN_minus_SRC_mad                | 0.570 |  1.000 |
| h2h:aug_vs_noaug_all_locked                             | 0.579 |  1.000 |
| full:rf:A3_IBD_nonwest_minus_west_posthoc               | 0.649 |  1.000 |
| strict:rf:A3_IBD_nonwest_minus_west_posthoc             | 0.668 |  1.000 |
| strict:rf:A3_CRC_nonwest_minus_west                     | 0.707 |  1.000 |
| stress/neighbour/N50/BURN_minus_SRC_mad                 | 0.770 |  1.000 |
| full:lasso:A3_IBD_nonwest_minus_west_posthoc            | 0.775 |  1.000 |
| full:rf:A3_T2D_nonwest_minus_west_posthoc               | 0.822 |  1.000 |
| full:rf:A3_CRC_nonwest_minus_west                       | 0.961 |  1.000 |

## Table S21. Contaminated burn-in in locked case–control cohorts
|   N |    pi |   pimax | method   |   units |   pops |   fpr |   p15 |   sens |
|----:|------:|--------:|:---------|--------:|-------:|------:|------:|-------:|
|  25 | 0.000 |   0.000 | BURN     |      12 |      6 | 0.077 | 0.126 |  0.280 |
|  25 | 0.000 |   0.000 | BURN-PAC |      12 |      6 | 0.000 | 0.000 |  0.000 |
|  25 | 0.000 |   0.000 | LAB      |      12 |      6 | 0.077 | 0.126 |  0.280 |
|  25 | 0.000 |   0.000 | SRC      |      12 |      6 | 0.178 | 0.395 |  0.415 |
|  25 | 0.010 |   0.010 | BURN     |      12 |      6 | 0.075 | 0.125 |  0.277 |
|  25 | 0.010 |   0.010 | BURN-PAC |      12 |      6 | 0.000 | 0.000 |  0.000 |
|  25 | 0.010 |   0.010 | LAB      |      12 |      6 | 0.075 | 0.125 |  0.277 |
|  25 | 0.010 |   0.010 | SRC      |      12 |      6 | 0.178 | 0.398 |  0.415 |
|  25 | 0.050 |   0.010 | BURN     |      12 |      6 | 0.067 | 0.102 |  0.250 |
|  25 | 0.050 |   0.010 | BURN-PAC |      12 |      6 | 0.000 | 0.000 |  0.000 |
|  25 | 0.050 |   0.010 | LAB      |      12 |      6 | 0.075 | 0.125 |  0.278 |
|  25 | 0.050 |   0.010 | SRC      |      12 |      6 | 0.178 | 0.396 |  0.415 |
|  25 | 0.050 |   0.050 | BURN     |      12 |      6 | 0.069 | 0.103 |  0.255 |
|  25 | 0.050 |   0.050 | BURN-PAC |      12 |      6 | 0.000 | 0.000 |  0.000 |
|  25 | 0.050 |   0.050 | LAB      |      12 |      6 | 0.077 | 0.128 |  0.280 |
|  25 | 0.050 |   0.050 | SRC      |      12 |      6 | 0.178 | 0.399 |  0.415 |
|  25 | 0.100 |   0.100 | BURN     |      14 |      7 | 0.056 | 0.062 |  0.278 |
|  25 | 0.100 |   0.100 | BURN-PAC |      14 |      7 | 0.000 | 0.000 |  0.000 |
|  25 | 0.100 |   0.100 | LAB      |      12 |      6 | 0.076 | 0.112 |  0.279 |
|  25 | 0.100 |   0.100 | SRC      |      14 |      7 | 0.159 | 0.345 |  0.463 |
|  50 | 0.000 |   0.000 | BURN     |       6 |      3 | 0.099 | 0.137 |  0.245 |
|  50 | 0.000 |   0.000 | BURN-PAC |       6 |      3 | 0.040 | 0.004 |  0.124 |
|  50 | 0.000 |   0.000 | LAB      |       6 |      3 | 0.099 | 0.137 |  0.245 |
|  50 | 0.000 |   0.000 | SRC      |       6 |      3 | 0.288 | 0.666 |  0.464 |
|  50 | 0.010 |   0.010 | BURN     |       6 |      3 | 0.099 | 0.137 |  0.244 |
|  50 | 0.010 |   0.010 | BURN-PAC |       6 |      3 | 0.039 | 0.002 |  0.124 |
|  50 | 0.010 |   0.010 | LAB      |       6 |      3 | 0.099 | 0.137 |  0.244 |
|  50 | 0.010 |   0.010 | SRC      |       6 |      3 | 0.287 | 0.664 |  0.464 |
|  50 | 0.050 |   0.010 | BURN     |       6 |      3 | 0.093 | 0.114 |  0.234 |
|  50 | 0.050 |   0.010 | BURN-PAC |       6 |      3 | 0.036 | 0.002 |  0.115 |
|  50 | 0.050 |   0.010 | LAB      |       6 |      3 | 0.099 | 0.140 |  0.245 |
|  50 | 0.050 |   0.010 | SRC      |       6 |      3 | 0.288 | 0.667 |  0.464 |
|  50 | 0.050 |   0.050 | BURN     |       6 |      3 | 0.075 | 0.052 |  0.202 |
|  50 | 0.050 |   0.050 | BURN-PAC |       6 |      3 | 0.037 | 0.007 |  0.117 |
|  50 | 0.050 |   0.050 | LAB      |       6 |      3 | 0.100 | 0.146 |  0.247 |
|  50 | 0.050 |   0.050 | SRC      |       6 |      3 | 0.288 | 0.664 |  0.464 |
|  50 | 0.100 |   0.100 | BURN     |       6 |      3 | 0.066 | 0.028 |  0.184 |
|  50 | 0.100 |   0.100 | BURN-PAC |       6 |      3 | 0.016 | 0.001 |  0.059 |
|  50 | 0.100 |   0.100 | LAB      |       6 |      3 | 0.098 | 0.135 |  0.244 |
|  50 | 0.100 |   0.100 | SRC      |       6 |      3 | 0.288 | 0.664 |  0.464 |
| 100 | 0.000 |   0.000 | BURN     |       6 |      3 | 0.098 | 0.096 |  0.246 |
| 100 | 0.000 |   0.000 | BURN-PAC |       6 |      3 | 0.048 | 0.006 |  0.150 |
| 100 | 0.000 |   0.000 | LAB      |       6 |      3 | 0.098 | 0.096 |  0.246 |
| 100 | 0.000 |   0.000 | SRC      |       6 |      3 | 0.289 | 0.657 |  0.464 |
| 100 | 0.010 |   0.010 | BURN     |       6 |      3 | 0.087 | 0.052 |  0.227 |
| 100 | 0.010 |   0.010 | BURN-PAC |       6 |      3 | 0.048 | 0.003 |  0.148 |
| 100 | 0.010 |   0.010 | LAB      |       6 |      3 | 0.098 | 0.090 |  0.247 |
| 100 | 0.010 |   0.010 | SRC      |       6 |      3 | 0.288 | 0.664 |  0.464 |
| 100 | 0.050 |   0.010 | BURN     |       6 |      3 | 0.082 | 0.040 |  0.219 |
| 100 | 0.050 |   0.010 | BURN-PAC |       6 |      3 | 0.044 | 0.003 |  0.138 |
| 100 | 0.050 |   0.010 | LAB      |       6 |      3 | 0.099 | 0.089 |  0.247 |
| 100 | 0.050 |   0.010 | SRC      |       6 |      3 | 0.288 | 0.657 |  0.464 |
| 100 | 0.050 |   0.050 | BURN     |       6 |      3 | 0.082 | 0.050 |  0.218 |
| 100 | 0.050 |   0.050 | BURN-PAC |       6 |      3 | 0.046 | 0.003 |  0.141 |
| 100 | 0.050 |   0.050 | LAB      |       6 |      3 | 0.097 | 0.091 |  0.245 |
| 100 | 0.050 |   0.050 | SRC      |       6 |      3 | 0.286 | 0.643 |  0.464 |
| 100 | 0.100 |   0.100 | BURN     |       6 |      3 | 0.075 | 0.029 |  0.206 |
| 100 | 0.100 |   0.100 | BURN-PAC |       6 |      3 | 0.040 | 0.001 |  0.127 |
| 100 | 0.100 |   0.100 | LAB      |       6 |      3 | 0.098 | 0.083 |  0.246 |
| 100 | 0.100 |   0.100 | SRC      |       6 |      3 | 0.287 | 0.656 |  0.464 |
| 200 | 0.000 |   0.000 | BURN     |       4 |      2 | 0.098 | 0.079 |  0.281 |
| 200 | 0.000 |   0.000 | BURN-PAC |       4 |      2 | 0.064 | 0.015 |  0.210 |
| 200 | 0.000 |   0.000 | LAB      |       4 |      2 | 0.098 | 0.079 |  0.281 |
| 200 | 0.000 |   0.000 | SRC      |       4 |      2 | 0.119 | 0.409 |  0.313 |
| 200 | 0.010 |   0.010 | BURN     |       4 |      2 | 0.091 | 0.070 |  0.268 |
| 200 | 0.010 |   0.010 | BURN-PAC |       4 |      2 | 0.062 | 0.006 |  0.208 |
| 200 | 0.010 |   0.010 | LAB      |       4 |      2 | 0.098 | 0.094 |  0.282 |
| 200 | 0.010 |   0.010 | SRC      |       4 |      2 | 0.118 | 0.421 |  0.314 |
| 200 | 0.050 |   0.010 | BURN     |       4 |      2 | 0.085 | 0.031 |  0.254 |
| 200 | 0.050 |   0.010 | BURN-PAC |       4 |      2 | 0.057 | 0.003 |  0.199 |
| 200 | 0.050 |   0.010 | LAB      |       4 |      2 | 0.100 | 0.081 |  0.282 |
| 200 | 0.050 |   0.010 | SRC      |       4 |      2 | 0.121 | 0.396 |  0.313 |
| 200 | 0.050 |   0.050 | BURN     |       4 |      2 | 0.084 | 0.022 |  0.253 |
| 200 | 0.050 |   0.050 | BURN-PAC |       4 |      2 | 0.050 | 0.000 |  0.188 |
| 200 | 0.050 |   0.050 | LAB      |       4 |      2 | 0.098 | 0.049 |  0.282 |
| 200 | 0.050 |   0.050 | SRC      |       4 |      2 | 0.119 | 0.395 |  0.313 |
| 200 | 0.100 |   0.100 | BURN     |       4 |      2 | 0.073 | 0.004 |  0.230 |
| 200 | 0.100 |   0.100 | BURN-PAC |       4 |      2 | 0.046 | 0.001 |  0.176 |
| 200 | 0.100 |   0.100 | LAB      |       4 |      2 | 0.099 | 0.045 |  0.282 |
| 200 | 0.100 |   0.100 | SRC      |       4 |      2 | 0.119 | 0.421 |  0.313 |

## Table S22. Post hoc: within-site non-random burn-in (covariate halves + accession order, N = 100) and fair A5 comparison
{
 "within_site_N100": {
  "burn_mad": 0.03318196268804906,
  "src_mad": 0.07807400763188906,
  "reduction": 0.574993474851469,
  "burn_p15": 0.12623737373737373,
  "src_p15": 0.14646464646464646,
  "diff": {
   "mean": -0.04489204494384,
   "lo": -0.06750649951854513,
   "hi": -0.026618814947877295,
   "pops": 13,
   "units": 198
  },
  "pops_better": 12,
  "pops": 13,
  "wilcoxon_pop_p": 0.000732421875
 },
 "A5_fair": {
  "units": 62,
  "local_perdraw_inband": 0.785967741935484,
  "units_with_country_ref": 46,
  "pops_with_country_ref": 8,
  "local_perdraw_inband_same_units": 0.7903260869565218,
  "country_inband_same_units": 0.45652173913043476
 },
 "Q_p_max_strict": 5.481888148742991e-10,
 "fold_max_abs_change_strict": 0.1428571428571428
}

Per population–test pair (strict, n >= 120): per-draw in-band share of 100 labelled local controls vs country reference:
| disease   | model   | pop                |   local_perdraw_inband |   country_fpr |   country_inband |
|:----------|:--------|:-------------------|-----------------------:|--------------:|-----------------:|
| CRC       | lasso   | AsnicarF_2021      |                  0.940 |         0.045 |            0.000 |
| CRC       | lasso   | BritoIL_2016       |                  0.595 |       nan     |          nan     |
| CRC       | lasso   | JieZ_2017          |                  0.450 |         0.197 |            0.000 |
| CRC       | lasso   | LeChatelierE_2013  |                  0.850 |         0.099 |            1.000 |
| CRC       | lasso   | LifeLinesDeep_2016 |                  0.900 |         0.133 |            1.000 |
| CRC       | lasso   | MehtaRS_2018       |                  0.855 |         0.058 |            1.000 |
| CRC       | lasso   | QinJ_2012          |                  0.740 |         0.110 |            1.000 |
| CRC       | lasso   | SchirmerM_2016     |                  0.875 |         0.066 |            1.000 |
| CRC       | lasso   | XieH_2016          |                  0.755 |         0.225 |            0.000 |
| CRC       | lasso   | ZeeviD_2015        |                  0.875 |       nan     |          nan     |
| CRC       | rf      | AsnicarF_2021      |                  0.920 |         0.048 |            0.000 |
| CRC       | rf      | BritoIL_2016       |                  0.650 |       nan     |          nan     |
| CRC       | rf      | JieZ_2017          |                  0.425 |         0.172 |            0.000 |
| CRC       | rf      | LeChatelierE_2013  |                  0.815 |         0.106 |            1.000 |
| CRC       | rf      | LifeLinesDeep_2016 |                  0.895 |         0.209 |            0.000 |
| CRC       | rf      | MehtaRS_2018       |                  0.845 |         0.036 |            0.000 |
| CRC       | rf      | QinJ_2012          |                  0.695 |         0.162 |            0.000 |
| CRC       | rf      | SchirmerM_2016     |                  0.905 |         0.046 |            0.000 |
| CRC       | rf      | XieH_2016          |                  0.700 |         0.213 |            0.000 |
| CRC       | rf      | ZeeviD_2015        |                  0.910 |       nan     |          nan     |
| IBD       | lasso   | AsnicarF_2021      |                  0.910 |         0.132 |            1.000 |
| IBD       | lasso   | BritoIL_2016       |                  0.665 |       nan     |          nan     |
| IBD       | lasso   | JieZ_2017          |                  0.445 |         0.164 |            0.000 |
| IBD       | lasso   | LeChatelierE_2013  |                  0.850 |         0.096 |            1.000 |
| IBD       | lasso   | LifeLinesDeep_2016 |                  0.930 |         0.064 |            1.000 |
| IBD       | lasso   | MehtaRS_2018       |                  0.900 |         0.052 |            1.000 |
| IBD       | lasso   | QinJ_2012          |                  0.805 |         0.185 |            0.000 |
| IBD       | lasso   | SchirmerM_2016     |                  0.880 |         0.141 |            1.000 |
| IBD       | lasso   | XieH_2016          |                  0.730 |         0.089 |            1.000 |
| IBD       | lasso   | YachidaS_2019      |                  0.795 |       nan     |          nan     |
| IBD       | lasso   | ZeeviD_2015        |                  0.905 |       nan     |          nan     |
| IBD       | rf      | AsnicarF_2021      |                  0.895 |         0.140 |            1.000 |
| IBD       | rf      | BritoIL_2016       |                  0.610 |       nan     |          nan     |
| IBD       | rf      | JieZ_2017          |                  0.435 |         0.066 |            1.000 |
| IBD       | rf      | LeChatelierE_2013  |                  0.830 |         0.089 |            1.000 |
| IBD       | rf      | LifeLinesDeep_2016 |                  0.940 |         0.084 |            1.000 |
| IBD       | rf      | MehtaRS_2018       |                  0.870 |         0.016 |            0.000 |
| IBD       | rf      | QinJ_2012          |                  0.675 |         0.127 |            1.000 |
| IBD       | rf      | SchirmerM_2016     |                  0.910 |         0.116 |            1.000 |
| IBD       | rf      | XieH_2016          |                  0.745 |         0.095 |            1.000 |
| IBD       | rf      | YachidaS_2019      |                  0.800 |       nan     |          nan     |
| IBD       | rf      | ZeeviD_2015        |                  0.875 |       nan     |          nan     |
| T2D       | lasso   | AsnicarF_2021      |                  0.885 |         0.007 |            0.000 |
| T2D       | lasso   | BritoIL_2016       |                  0.660 |       nan     |          nan     |
| T2D       | lasso   | JieZ_2017          |                  0.410 |         0.516 |            0.000 |
| T2D       | lasso   | LeChatelierE_2013  |                  0.840 |         0.182 |            0.000 |
| T2D       | lasso   | LifeLinesDeep_2016 |                  0.885 |         0.256 |            0.000 |
| T2D       | lasso   | MehtaRS_2018       |                  0.845 |         0.247 |            0.000 |
| T2D       | lasso   | SchirmerM_2016     |                  0.855 |         0.011 |            0.000 |
| T2D       | lasso   | XieH_2016          |                  0.740 |         0.320 |            0.000 |
| T2D       | lasso   | YachidaS_2019      |                  0.760 |       nan     |          nan     |
| T2D       | lasso   | ZeeviD_2015        |                  0.900 |       nan     |          nan     |
| T2D       | rf      | AsnicarF_2021      |                  0.855 |         0.030 |            0.000 |
| T2D       | rf      | BritoIL_2016       |                  0.680 |       nan     |          nan     |
| T2D       | rf      | JieZ_2017          |                  0.460 |         0.311 |            0.000 |
| T2D       | rf      | LeChatelierE_2013  |                  0.820 |         0.058 |            1.000 |
| T2D       | rf      | LifeLinesDeep_2016 |                  0.935 |         0.301 |            0.000 |
| T2D       | rf      | MehtaRS_2018       |                  0.865 |         0.127 |            1.000 |
| T2D       | rf      | SchirmerM_2016     |                  0.895 |         0.022 |            0.000 |
| T2D       | rf      | XieH_2016          |                  0.750 |         0.308 |            0.000 |
| T2D       | rf      | YachidaS_2019      |                  0.775 |       nan     |          nan     |
| T2D       | rf      | ZeeviD_2015        |                  0.920 |       nan     |          nan     |

## Table S23. Post hoc: de-duplication at r > 0.95 (same rules), strict-set heterogeneity and augmentation
{
 "threshold": 0.95,
 "extra_removed": 8,
 "pairs": {
  "CosteaPI_2017~WirbelJ_2018": 6,
  "LeChatelierE_2013~MetaCardis_2020_a": 4,
  "DhakanDB_2019~GuptaA_2019": 2,
  "JieZ_2017~QinJ_2012": 2,
  "AsnicarF_2021~XieH_2016": 1
 },
 "heterogeneity_strict": {
  "CRC_lasso": {
   "populations": 32,
   "I2": 0.8039438702458661,
   "pi_lo": 0.013394303857135872,
   "pi_hi": 0.21834504893430487
  },
  "CRC_rf": {
   "populations": 32,
   "I2": 0.7057649552848297,
   "pi_lo": 0.01610873360907105,
   "pi_hi": 0.14410904946629208
  },
  "IBD_lasso": {
   "populations": 35,
   "I2": 0.9530743589247241,
   "pi_lo": 0.01114281661321342,
   "pi_hi": 0.6302346261143515
  },
  "IBD_rf": {
   "populations": 35,
   "I2": 0.9532887616907819,
   "pi_lo": 0.004830316390255265,
   "pi_hi": 0.6460472223349413
  },
  "T2D_lasso": {
   "populations": 34,
   "I2": 0.9441551326147589,
   "pi_lo": 0.01835963967808453,
   "pi_hi": 0.5434890658511622
  },
  "T2D_rf": {
   "populations": 34,
   "I2": 0.9111917711422564,
   "pi_lo": 0.007919762199098785,
   "pi_hi": 0.3431821277570792
  }
 },
 "augmentation_IBD_T2D_mean_abs_err": "{('IBD', 'lasso', False): 0.1024, ('IBD', 'lasso', True): 0.0671, ('IBD', 'rf', False): 0.1026, ('IBD', 'rf', True): 0.0587, ('T2D', 'lasso', False): 0.1135, ('T2D', 'lasso', True): 0.0834, ('T2D', 'rf', False): 0.0591, ('T2D', 'rf', True): 0.0991}",
 "GuptaA": [
  {
   "disease": "IBD",
   "model": "lasso",
   "aug": false,
   "pop": "GuptaA_2019",
   "fpr": 0.621,
   "err": 0.521
  },
  {
   "disease": "IBD",
   "model": "lasso",
   "aug": true,
   "pop": "GuptaA_2019",
   "fpr": 0.034,
   "err": 0.066
  },
  {
   "disease": "IBD",
   "model": "rf",
   "aug": false,
   "pop": "GuptaA_2019",
   "fpr": 0.759,
   "err": 0.659
  },
  {
   "disease": "IBD",
   "model": "rf",
   "aug": true,
   "pop": "GuptaA_2019",
   "fpr": 0.103,
   "err": 0.003
  },
  {
   "disease": "T2D",
   "model": "lasso",
   "aug": false,
   "pop": "GuptaA_2019",
   "fpr": 0.103,
   "err": 0.003
  },
  {
   "disease": "T2D",
   "model": "lasso",
   "aug": true,
   "pop": "GuptaA_2019",
   "fpr": 0.069,
   "err": 0.031
  },
  {
   "disease": "T2D",
   "model": "rf",
   "aug": false,
   "pop": "GuptaA_2019",
   "fpr": 0.034,
   "err": 0.066
  },
  {
   "disease": "T2D",
   "model": "rf",
   "aug": true,
   "pop": "GuptaA_2019",
   "fpr": 0.0,
   "err": 0.1
  }
 ]
}

## Table S24. Post hoc: local-vs-country reference by population, and Holm summary
{
 "family_size": 34,
 "surviving": [
  "stress/NX1_pooled/N50/BURN_minus_SRC_mad",
  "strict:lasso:A3_T2D_nonwest_minus_west_posthoc",
  "random/all_full/N100/BURN_minus_SRC_mad",
  "stress/accession/N50/BURN_minus_SRC_mad",
  "stress/accession/N100/BURN_minus_SRC_mad",
  "random/all_full/N100/BURN_minus_ALIGN_mad",
  "within-site N100 (post hoc)",
  "random/all_strict/N100/BURN_minus_SRC_mad",
  "random/all_strict/N100/ALIGN_minus_SRC_mad",
  "random/all_full/N100/ALIGN_minus_SRC_mad"
 ],
 "A5_pop": {
  "populations": 8,
  "mean_diff": 0.32942708333333337,
  "pops_local_better": 8,
  "wilcoxon_p": 0.0078125
 }
}

## Table S25. Post hoc: per 1,000 people screened at 1% prevalence (pooled locked case–control cohorts, N = 100, pi = pi_max = 0.01; optimistic because sensitivity comes from diagnosed patients)
| method   |   sens |   fpr |   ppv |   false_positives_per_1000 |   cases_detected_per_1000 |
|:---------|-------:|------:|------:|---------------------------:|--------------------------:|
| BURN     |  0.227 | 0.087 | 0.026 |                     86.300 |                     2.270 |
| BURN-PAC |  0.148 | 0.048 | 0.030 |                     47.100 |                     1.480 |
| LAB      |  0.247 | 0.098 | 0.025 |                     97.200 |                     2.470 |
| SRC      |  0.464 | 0.288 | 0.016 |                    285.200 |                     4.640 |
