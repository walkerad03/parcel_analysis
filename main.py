import polars as pl


def better_main() -> None:
    mls_df = pl.read_excel("data/mls.xlsx")

    parcels_df = pl.read_excel("data/parcels.xlsx")

    mls_df = mls_df.filter(
        (pl.col("St") == "ACT "),
        (pl.col("Price") <= 2_000_000),
    )

    mls_df = mls_df.with_columns(
        cleaned_pid=pl.col("Parcel Number").str.replace_all("-", "")
    )

    parcels_df = parcels_df.with_columns(
        cleaned_pid=pl.col("ParcelNumb").str.replace_all("-", "")
    )

    result = mls_df.join(parcels_df, on="cleaned_pid", how="inner")
    result = result.sort("LP/Acres")

    print(result.columns)

    result.write_csv("results.csv")
    result.write_excel("results.xlsx")

    result = result.select(
        [
            "Address",
            "City",
            "Price",
            "Approximate Acres",
            "LP/Acres",
            "Zoning Code",
        ]
    )

    print(result)
    print(f"Eligible Parcels: {len(result)}")


if __name__ == "__main__":
    better_main()
