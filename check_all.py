import pandas as pd
import numpy as np
import sklearn
import lightgbm as lgb
import xgboost as xgb
from imblearn import __version__ as imb_version
import mlxtend

print("🎉 所有库安装成功！")
print(f"Pandas 版本: {pd.__version__}")
print(f"NumPy 版本: {np.__version__}")
print(f"Scikit-learn 版本: {sklearn.__version__}")
print(f"LightGBM 版本: {lgb.__version__}")
print(f"XGBoost 版本: {xgb.__version__}")
print(f"Imbalanced-learn 版本: {imb_version}")
print(f"MLxtend 版本: {mlxtend.__version__}")