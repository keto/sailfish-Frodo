Summary: Commodore 64 emulator
Name: Frodo
Version: 4.5
Release: 0
License: GPL-2.0-or-later
URL: http://frodo.cebix.net/
Source0: %{name}-%{version}.tar.gz
Patch1: 0001-backport-Fix-build-without-GTK.patch
Patch2: 0002-backport-Make-GTK-optional.patch
Patch3: 0003-Enable-commandline-parsing-without-GTK.patch
Patch4: 0004-Handle-display-orientation-changes.patch

BuildRequires: gcc-c++
BuildRequires: make
BuildRequires: autoconf
BuildRequires: autoconf-archive
BuildRequires: automake
BuildRequires: libtool
BuildRequires: pkgconfig(sdl2)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: desktop-file-utils

%description
Frodo is a free, portable Commodore 64 emulator that runs on a variety
of platforms, with a focus on the exact reproduction of special graphical
effects possible on the C64.

Frodo comes in two flavors: The regular "Frodo" which uses a cycle-exact
emulation, and the simplified "Frodo Lite" which is less compatible but runs
better on slower machines.

%package Lite
Summary: Commodore 64 emulator (Lite version)

%description Lite
%{summary}.
Less compatible but runs better on slower machines.

%package docs
Summary: Commodore 64 emulator docs

%description docs
%{summary}.


%prep
%autosetup -p1 -n %{name}-%{version}/upstream


%build
autoreconf -fvi
%configure
%make_build


%install
%make_install

# Remove the GTK setting UI files
rm -r %{buildroot}%{_datadir}/%{name}

cp %{buildroot}%{_datadir}/icons/hicolor/128x128/apps/%{name}.png \
   %{buildroot}%{_datadir}/icons/hicolor/128x128/apps/%{name}Lite.png

sed -i 's/%{name}.png/%{name}Lite.png/' \
   %{buildroot}%{_datadir}/applications/%{name}Lite.desktop

# Validate desktop files
desktop-file-validate \
   %{buildroot}%{_datadir}/applications/%{name}.desktop
desktop-file-validate \
   %{buildroot}%{_datadir}/applications/%{name}Lite.desktop


%files
%license COPYING
%{_bindir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/128x128/apps/%{name}.png
%{_datadir}/mime/packages/vnd.cbm-%{name}.xml

%files Lite
%license COPYING
%{_bindir}/%{name}Lite
%{_datadir}/applications/%{name}Lite.desktop
%{_datadir}/icons/hicolor/128x128/apps/%{name}Lite.png

%files docs
%doc %{_docdir}/%{name}
%exclude %{_docdir}/%{name}/COPYING
