{ pkgs, lib, config, inputs, ... }:

{
  # https://devenv.sh/basics/
  env.QT_QPA_PLATFORM = "wayland";
  env.PYTHONPATH = "src";
  env.LD_LIBRARY_PATH = lib.join ":" (builtins.map (x: "${x}/lib") [
    pkgs.libGL
    pkgs.libxkbcommon
    pkgs.fontconfig.lib
    pkgs.xorg.libX11
    pkgs.libglibutil
    pkgs.glib.out
    pkgs.libz.out
    pkgs.freetype.out
    pkgs.zstd.out
    pkgs.dbus.lib
    # pkgs.egl-wayland.out
    pkgs.wayland.out
  ]);
    # "${pkgs.libGL}/lib:${pkgs.libxkbcommon}/lib:${pkgs.fontconfig.lib}/lib:${pkgs.xorg.libX11}/lib";

  # https://devenv.sh/packages/
  packages = [ pkgs.git ];

  # https://devenv.sh/languages/
  languages.python = {
    enable = true;
    uv = {
      enable = true;
      # sync = true;
    };
    # package = pkgs.python313.withPackages (ps: [
    #   ps.pyQt6
    # ]);
    libraries = [
    ];
  };

  # https://devenv.sh/processes/
  # processes.dev.exec = "${lib.getExe pkgs.watchexec} -n -- ls -la";

  # https://devenv.sh/services/
  # services.postgres.enable = true;

  # https://devenv.sh/scripts/
  # scripts.rvrun = {
  #   exec = ''
  #     print(hi)
  #   '';
  #   package = config.languages.python.package;
  #   description = "runs quick-menu";
  # };

  # https://devenv.sh/basics/
  # enterShell = ''
  #   hello         # Run scripts directly
  #   git --version # Use packages
  # '';

  # https://devenv.sh/tasks/
  # tasks = {
  #   "myproj:setup".exec = "mytool build";
  #   "devenv:enterShell".after = [ "myproj:setup" ];
  # };

  # https://devenv.sh/tests/
  # enterTest = ''
  #   echo "Running tests"
  #   git --version | grep --color=auto "${pkgs.git.version}"
  # '';

  # https://devenv.sh/git-hooks/
  # git-hooks.hooks.shellcheck.enable = true;

  # See full reference at https://devenv.sh/reference/options/
}
