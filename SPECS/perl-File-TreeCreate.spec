Name:           perl-File-TreeCreate
Version:        0.0.1
Release:        1%{?dist}
Summary:        Recursively create a directory tree
Summary(ru):    Рекурсивное создание дерева каталогов

License:        MIT
URL:            https://metacpan.org/release/File-TreeCreate
Source0:        https://cpan.metacpan.org/modules/by-module/File/File-TreeCreate-%{version}.tar.gz

# RU: Мета-информация НАЙС.ОС (обязательные поля).
# EN: NiceOS metadata (mandatory fields).
Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  coreutils
BuildRequires:  perl
BuildRequires:  perl(Module::Build) >= 0.28
BuildRequires:  perl(autodie)
BuildRequires:  perl(blib)
BuildRequires:  perl(Carp)
BuildRequires:  perl(File::Path)
BuildRequires:  perl(File::Spec)
BuildRequires:  perl(IO::Handle)
BuildRequires:  perl(IPC::Open3)
BuildRequires:  perl(strict)
BuildRequires:  perl(Test::More) >= 0.88
BuildRequires:  perl(warnings)

%description
File::TreeCreate is a small Perl helper module to recursively create a directory
tree (similar to "mkdir -p"). It is typically used to ensure a path exists before
writing files, with consistent error handling.

%description -l ru
File::TreeCreate — небольшой вспомогательный модуль Perl для рекурсивного
создания дерева каталогов (аналогично "mkdir -p"). Обычно используется, чтобы
гарантированно создать путь перед записью файлов, с аккуратной обработкой ошибок.

%prep
%setup -q -n File-TreeCreate-%{version}

%build
# RU: Сборка через Module::Build (Build.PL); сохраняем исходную семантику.
# EN: Build via Module::Build (Build.PL); keep original semantics.
%{__perl} Build.PL --installdirs=vendor
./Build

%install
%{__rm} -rf %{buildroot}
./Build install --destdir=%{buildroot} --create_packlist=0

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
./Build test

%files -f %{name}.files
%license LICENSE
%doc Changes README

%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 0.0.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
