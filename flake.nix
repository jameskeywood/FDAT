{
  description = "Free Data Analysis Tool";

  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs?ref=nixos-unstable";
  };

  outputs = { self, nixpkgs }: let 
    pkgs = nixpkgs.legacyPackages.x86_64-linux;
  in {

    devShell.x86_64-linux = pkgs.mkShell {
      buildInputs = [
        (pkgs.python3.withPackages (python-pkgs: [
          python-pkgs.yfinance
          python-pkgs.pyiceberg
          python-pkgs.pyarrow
          python-pkgs.pydantic
          python-pkgs.pandas
          python-pkgs.duckdb
          python-pkgs.jinja2
          python-pkgs.matplotlib
          python-pkgs.mplfinance
          python-pkgs.sqlalchemy
        ]))
        pkgs.duckdb
      ];
    };

  };
}

