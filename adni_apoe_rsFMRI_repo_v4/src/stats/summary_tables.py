import os, numpy as np, pandas as pd
from scipy import stats
from src import config

def table1(meta_csv=None, out_csv=None):
    meta_csv = meta_csv or config.paths.meta_csv
    out_csv = out_csv or os.path.join(config.paths.outputs_dir, "table1_demographics.csv")
    os.makedirs(config.paths.outputs_dir, exist_ok=True)
    df = pd.read_csv(meta_csv)
    def summary(sub):
        return pd.Series({
            "N": len(sub),
            "Age_mean": sub["age"].mean(),
            "Age_sd": sub["age"].std(ddof=1),
            "Female_%": (sub["sex"]==1).mean()*100,
            "meanFD_mean": sub["meanFD"].mean(),
            "meanFD_sd": sub["meanFD"].std(ddof=1),
            "CN_n": (sub["diagnosis"]=="CN").sum(),
            "MCI_n": (sub["diagnosis"]=="MCI").sum(),
            "AD_n": (sub["diagnosis"]=="AD").sum(),
        })
    out = pd.DataFrame({"Overall": summary(df)})
    out["APOE_neg"] = summary(df[df["apoe_e4_positive"]==0])
    out["APOE_pos"] = summary(df[df["apoe_e4_positive"]==1])
    out.to_csv(out_csv)
    return out_csv

def table2(meta_csv=None, out_csv=None):
    meta_csv = meta_csv or config.paths.meta_csv
    out_csv = out_csv or os.path.join(config.paths.outputs_dir, "table2_covariates_tests.csv")
    os.makedirs(config.paths.outputs_dir, exist_ok=True)
    df = pd.read_csv(meta_csv)
    g0 = df[df["apoe_e4_positive"]==0]
    g1 = df[df["apoe_e4_positive"]==1]
    t_age, p_age = stats.ttest_ind(g0["age"], g1["age"], equal_var=False, nan_policy="omit")
    t_fd, p_fd = stats.ttest_ind(g0["meanFD"], g1["meanFD"], equal_var=False, nan_policy="omit")
    sex_tab = pd.crosstab(df["apoe_e4_positive"], df["sex"])
    if sex_tab.shape == (2,2):
        from scipy.stats import chi2_contingency
        chi2_sex, p_sex, _, _ = chi2_contingency(sex_tab)
    else:
        chi2_sex, p_sex = np.nan, np.nan
    dx_tab = pd.crosstab(df["apoe_e4_positive"], df["diagnosis"])
    if dx_tab.shape[0]==2 and dx_tab.shape[1]>=2:
        from scipy.stats import chi2_contingency
        chi2_dx, p_dx, _, _ = chi2_contingency(dx_tab)
    else:
        chi2_dx, p_dx = np.nan, np.nan
    out = pd.DataFrame({
        "test": ["Age (Welch t)", "meanFD (Welch t)", "Sex (Chi-square)", "Diagnosis (Chi-square)"],
        "statistic": [t_age, t_fd, chi2_sex, chi2_dx],
        "p_value": [p_age, p_fd, p_sex, p_dx]
    })
    out.to_csv(out_csv, index=False)
    return out_csv
