import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="CSV Explorer", layout="wide")
st.title("CSV Explorer")
st.write("Upload a CSV file, explore data, and download filtered results")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file:
  #Read CSV
  df = pd.read_csv(uploaded_file)
  st.success(f"✅ Loaded {len(df)} rows × {len(df.columns)} columns.")

  # Preview
  st.subheader("Data Preview")
  st.dataframe(df.head(50), use_container_width=True)

  # Basic info
  st.subheader("Dataset Info")
  st.write("**Shape**", df.shape)
  st.write("**Columns:**", list(df.columns))
  st.write("**Missing values:**")
  st.write(df.isna().sum())

  # Select columns to view
  st.subheader("Column Filter")
  selected_cols = st.multiselect("Select columns to display", df.columns, default=df.columns.tolist())
  filtered_df = df[selected_cols]
  st.dataframe(filtered_df.head(50), use_container_width=True)

  # Quick summary stats
  st.subheader("Summary Statistics")
  st.write(df[selected_cols].describe())

  # Visualization
  st.subheader("Quick Visualization")
  numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
  if numeric_cols:
    col_x = st.selectbox("X-axis", numeric_cols)
    col_y = st.selectbox("Y-axis", numeric_cols, index=min(1, len(numeric_cols)-1))
    fig, ax = plt.subplots()
    ax.scatter(df[col_x], df[col_y], alpha=0.6)
    ax.set_xlabel(col_x)
    ax.set_ylabel(col_y)
    st.pyplot(fig)
  else:
    st.info("No numeric columns avaiable for plotting.")

  
  #Download filtered CSV
  st.subheader("Download Filtered CSV")
  csv = filtered_df.to_csv(index=False).encode("utf-8")
  st.download_button(
    "💾 Download CSV",
      csv,
      file_name="filtered.csv",
      mime="text/csv"
  )

else:
  st.info("👆 Upload a CSV file to start exploring.")
