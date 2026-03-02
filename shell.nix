{ pkgs ? import <nixpkgs> {} }:

let
  my-python = pkgs.python3;
  python-with-packages = my-python.withPackages (p: with p; [
    flask
    requests
    pip
    fastembed
  ]);
in
pkgs.mkShell {
  buildInputs = with pkgs; [
    python-with-packages
    sqlite
    sqlite-vec
  ];
}
