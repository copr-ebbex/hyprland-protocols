Name:           hyprland-protocols
Version:        0.2
Release:        %autorelease
Summary:        Wayland protocol extensions for Hyprland
BuildArch:      noarch

License:        BSD-3-Clause
URL:            https://github.com/hyprwm/hyprland-protocols
Source:         %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
Patch:          https://github.com/hyprwm/hyprland-protocols/commit/6dfee2264707c0bfd1ca064f28b4e0f856d2b55c.patch
Patch:          https://github.com/hyprwm/hyprland-protocols/commit/e06482e0e611130cd1929f75e8c1cf679e57d161.patch

BuildRequires:  meson

%description
%{summary}.

%package        devel
Summary:        Wayland protocol extensions for Hyprland

%description    devel
%{summary}.


%prep
%autosetup -p1


%build
%meson
%meson_build


%install
%meson_install


%files devel
%license LICENSE
%doc README.md
%{_datadir}/pkgconfig/%{name}.pc
%{_datadir}/%{name}/


%changelog
%autochangelog
