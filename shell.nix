{ pkgs ? import <nixpkgs> {} }:

pkgs.mkShell {
  buildInputs = [
    pkgs.python312
    pkgs.python312Packages.numpy
    pkgs.python312Packages.scipy
    pkgs.python312Packages.astropy
    pkgs.python312Packages.scikit-image
  ];

  shellHook = ''
    echo "Synthetic Flatfield environment ready!"
    echo "Run your script with: python make_synthetic_flat.py"
  '';
}
