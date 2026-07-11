%global tl_name pats-resume
%global tl_revision 74532

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	A LaTeX template for your resume
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/pats-resume
License:	mit
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/pats-resume.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/pats-resume.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides a compact and elegant template for your resume.

