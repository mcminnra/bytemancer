# TODO(human): Update stale documentation
"""Emacs surface: a `deftheme` .el file.

The palette is bound in a `let` under its token names, so faces reference
`,token` symbols instead of hex literals. Syntax, diff, git, and bracket faces
take their token from roles. Org, Treemacs, and non-color attributes (:box,
:height, :extend, :strike-through) are written here directly, since they are
Emacs rendering details with no cross-surface meaning.
"""

from bytemancer.model import OutputFile, Theme
from bytemancer.surfaces.vscode import SEMANTIC_TOKEN_ROLES

_RUST_ROLES = {
    # NOTE: Rust scopes and supertypes [ SOURCE: https://github.com/rust-lang/rust-analyzer/blob/master/editors/code/package.json ]
    "struct": "syntax.type",
    "builtinType": "syntax.type",
    "typeAlias": "syntax.type",
    "union": "syntax.type",
    "constParameter": "syntax.constant",
    "character": "syntax.string",
    "escapeSequence": "syntax.escape",
    "formatSpecifier": "syntax.punctuation",
    "attributeBracket": "syntax.punctuation",
    "lifetime": "syntax.keyword",
    "boolean": "syntax.keyword",
    "selfKeyword": "syntax.keyword",
    "selfTypeKeyword": "syntax.keyword",
    **{token: role for token, role in SEMANTIC_TOKEN_ROLES.items() if ":" not in token},
    **{
        token.removesuffix(":rust"): role
        for token, role in SEMANTIC_TOKEN_ROLES.items()
        if token.endswith(":rust")
    },
}


# TODO(human): Update stale documentation
def render(theme: Theme) -> list[OutputFile]:
    """Render the Emacs theme file."""

    def n(role: str) -> str:
        """Return the palette token behind a role's foreground."""
        return theme.role(role).fg.name

    def bg(role: str) -> str:
        """Return the palette token behind a role's background."""
        swatch = theme.role(role).bg
        if swatch is None:
            raise ValueError(f"role {role} has no bg")
        return swatch.name

    # TODO(human): Update stale documentation
    def frag(role: str, *, reset_slant: bool = False) -> str:
        """Return a role's `:foreground ,token` fragment with its style attributes."""
        r = theme.role(role)
        s = f":foreground ,{r.fg.name}"
        if r.bold:
            s += " :weight bold"
        if r.italic:
            s += " :slant italic"
        elif reset_slant:
            s += " :slant normal"
        if r.underline:
            s += f" :underline ,{r.fg.name}"
        return s

    let_bindings = "\n".join(f'      ({s.name} "{s.hex}")' for s in theme.palette.values())
    rust_faces = "\n".join(
        f'      ("{token}" {frag(role, reset_slant=True)})' for token, role in _RUST_ROLES.items()
    )

    content = f""";;; bytemancer-theme.el  --- Bytemancer - Theme custom tailored to mancing bytes -*- lexical-binding: t; -*-

;; Maintainer: Ryder McMinn
;; Author: Ryder McMinn
;; Version: 0.1.0
;; Package-Requires: ((emacs "27.1"))

;;; Commentary:

;; GENERATED FILE -- do not edit by hand.
;; Regenerate from the bytemancer repo.

;;; Code:


;;; Theme definition:
(deftheme bytemancer "Theme custom tailored to mancing bytes.")

(defvar bytemancer--rust-faces)

;; Palette (generated from palettes/base.toml)
(let (
{let_bindings}
    )

  (defconst bytemancer--rust-faces
    `(
{rust_faces}
      ))

  (custom-theme-set-faces
   'bytemancer

   ;; Basic faces
   `(default ((t (:background ,raised :foreground ,fg))))
   `(cursor ((t (:background ,{n("ui.cursor")}))))
   `(region ((t (:background ,selection))))
   `(highlight ((t (:background ,selection))))
   `(hl-line ((t (:background ,overlay))))
   `(fringe ((t (:background ,raised))))
   `(internal-border ((t (:background ,base))))
   `(child-frame-border ((t (:background ,base))))
   `(match ((t (:background ,selection :foreground ,yellow))))
   `(secondary-selection ((t (:background ,selection))))
   `(isearch ((t (:background ,{bg("ui.search.current")} :foreground ,{n("ui.search.current")} :weight bold))))
   `(isearch-fail ((t (:background ,red_bg :foreground ,red))))
   `(lazy-highlight ((t (:background ,{bg("ui.search.other")} :foreground ,{n("ui.search.other")}))))
   `(link ((t ({frag("ui.link")}))))

   ;; ANSI colors (Ghostel inherits these faces)
   `(ansi-color-black ((t (:foreground ,{n("ansi.black")}))))
   `(ansi-color-red ((t (:foreground ,{n("ansi.red")}))))
   `(ansi-color-green ((t (:foreground ,{n("ansi.green")}))))
   `(ansi-color-yellow ((t (:foreground ,{n("ansi.yellow")}))))
   `(ansi-color-blue ((t (:foreground ,{n("ansi.blue")}))))
   `(ansi-color-magenta ((t (:foreground ,{n("ansi.magenta")}))))
   `(ansi-color-cyan ((t (:foreground ,{n("ansi.cyan")}))))
   `(ansi-color-white ((t (:foreground ,{n("ansi.white")}))))
   `(ansi-color-bright-black ((t (:foreground ,{n("ansi.bright.black")}))))
   `(ansi-color-bright-red ((t (:foreground ,{n("ansi.bright.red")}))))
   `(ansi-color-bright-green ((t (:foreground ,{n("ansi.bright.green")}))))
   `(ansi-color-bright-yellow ((t (:foreground ,{n("ansi.bright.yellow")}))))
   `(ansi-color-bright-blue ((t (:foreground ,{n("ansi.bright.blue")}))))
   `(ansi-color-bright-magenta ((t (:foreground ,{n("ansi.bright.magenta")}))))
   `(ansi-color-bright-cyan ((t (:foreground ,{n("ansi.bright.cyan")}))))
   `(ansi-color-bright-white ((t (:foreground ,{n("ansi.bright.white")}))))

   ;; Completion faces
   `(completions-annotations ((t (:foreground ,fg_muted :slant italic))))
   `(show-paren-match ((t (:background ,purple :foreground ,raised :weight bold))))
   `(show-paren-mismatch ((t (:background ,red :foreground ,raised :weight bold))))
   `(window-divider ((t (:background nil :foreground ,raised))))
   `(vertical-border ((t (:background nil :foreground ,raised))))
   `(error ((t (:foreground ,red :weight bold))))
   `(warning ((t (:foreground ,orange :weight bold))))
   `(success ((t (:foreground ,green :weight bold))))

   ;; Font lock faces (syntax highlighting)
   `(font-lock-builtin-face ((t ({frag("syntax.builtin")}))))
   `(font-lock-comment-face ((t ({frag("syntax.comment")}))))
   `(font-lock-constant-face ((t ({frag("syntax.constant")}))))
   `(font-lock-number-face ((t ({frag("syntax.number")}))))
   `(font-lock-function-name-face ((t ({frag("syntax.function")}))))
   `(font-lock-keyword-face ((t ({frag("syntax.keyword")}))))
   `(font-lock-operator-face ((t ({frag("syntax.operator")}))))
   `(font-lock-string-face ((t ({frag("syntax.string")}))))
   `(font-lock-doc-face ((t ({frag("syntax.doc")}))))
   `(font-lock-type-face ((t ({frag("syntax.type")}))))
   `(font-lock-variable-name-face ((t ({frag("syntax.variable")}))))
   `(font-lock-variable-use-face ((t ({frag("syntax.variable")}))))
   `(font-lock-property-use-face ((t ({frag("syntax.property")}))))
   `(font-lock-warning-face ((t (:foreground ,red :weight bold))))

   ;; Helm
   `(helm-source-header ((t (:background ,overlay :foreground ,fg))))
   `(helm-selection ((t (:background ,selection))))
   `(helm-M-x-key ((t (:foreground ,yellow :box (:line-width 1 :color ,yellow)))))
   `(helm-match ((t (:foreground ,yellow))))
   `(helm-ff-prefix ((t (:background ,yellow :foreground ,raised))))
   `(helm-ff-directory ((t (:foreground ,red))))

   ;; Solaire
   `(solaire-default-face ((t (:background ,base :foreground ,fg))))
   `(solaire-fringe-face ((t (:background ,base :foreground ,fg))))
   `(solaire-line-number-face ((t (:background ,base :foreground ,fg_muted))))
   `(solaire-mode-line-face ((t (:background ,raised :foreground ,fg))))
   `(solaire-mode-line-inactive-face ((t (:background ,raised :foreground ,fg))))
   `(solaire-header-line-face ((t (:background ,raised :foreground ,fg))))

   ;; Mode line
   `(mode-line ((t (:background ,raised :foreground ,fg :box (:line-width 1 :color ,overlay)))))
   `(mode-line-inactive ((t (:background ,raised :foreground ,fg))))
   `(mode-line-active ((t (:background ,overlay :foreground ,fg))))
   `(mode-line-highlight ((t (:background ,purple :foreground ,raised))))

   ;; Header line
   `(header-line ((t (:background ,raised :foreground ,fg))))
   `(header-line-inactive ((t (:background ,raised :foreground ,fg))))

   ;; Minibuffer
   `(minibuffer-prompt ((t (:foreground ,purple :weight bold))))

   ;; Line numbers
   `(line-number ((t (:background ,raised :foreground ,{n("ui.line_number")}))))
   `(line-number-current-line ((t (:background ,raised :foreground ,{n("ui.line_number.active")} :weight bold))))

   ;; Diff mode (used by diff-hl-diff-goto-hunk)
   `(diff-added ((t (:background ,{n("diff.added.bg")}))))
   `(diff-removed ((t (:background ,{n("diff.removed.bg")}))))
   `(diff-refine-added ((t (:background ,{n("diff.added.emphasis")}))))
   `(diff-refine-removed ((t (:background ,{n("diff.removed.emphasis")}))))
   `(diff-header ((t (:background ,raised :foreground ,fg))))
   `(diff-file-header ((t (:background ,raised :foreground ,fg))))
   `(diff-hunk-header ((t (:background ,selection :foreground ,fg))))

   ;; Ediff
   `(ediff-current-diff-A ((t (:background ,{n("diff.removed.bg")}))))
   `(ediff-current-diff-B ((t (:background ,{n("diff.added.bg")}))))
   `(ediff-fine-diff-A ((t (:background ,{n("diff.removed.emphasis")}))))
   `(ediff-fine-diff-B ((t (:background ,{n("diff.added.emphasis")}))))
   `(ediff-even-diff-A ((t (:background ,{n("diff.removed.bg")}))))
   `(ediff-even-diff-B ((t (:background ,{n("diff.added.bg")}))))
   `(ediff-odd-diff-A ((t (:background ,{n("diff.removed.bg")}))))
   `(ediff-odd-diff-B ((t (:background ,{n("diff.added.bg")}))))

   ;; Magit Diff
   `(magit-diff-added ((t (:background ,{n("diff.added.bg")}))))
   `(magit-diff-added-highlight ((t (:background ,{n("diff.added.emphasis")}))))
   `(magit-diff-removed ((t (:background ,{n("diff.removed.bg")}))))
   `(magit-diff-removed-highlight ((t (:background ,{n("diff.removed.emphasis")}))))
   `(magit-diff-context ((t (:foreground ,fg))))
   `(magit-diff-context-highlight ((t (:background ,raised :foreground ,fg))))
   `(magit-diff-hunk-heading ((t (:background ,overlay :foreground ,fg))))
   `(magit-diff-hunk-heading-highlight ((t (:background ,selection :foreground ,fg))))
   `(magit-section-highlight ((t (:background ,overlay))))

   ;; Rainbow Delimiters
   `(rainbow-delimiters-base-error-face ((t (:foreground ,red))))
   `(rainbow-delimiters-base-face ((t (:foreground ,fg))))
   `(rainbow-delimiters-depth-1-face ((t (:foreground ,{n("ui.bracket.1")}))))
   `(rainbow-delimiters-depth-2-face ((t (:foreground ,{n("ui.bracket.2")}))))
   `(rainbow-delimiters-depth-3-face ((t (:foreground ,{n("ui.bracket.3")}))))
   `(rainbow-delimiters-depth-4-face ((t (:foreground ,{n("ui.bracket.1")}))))
   `(rainbow-delimiters-depth-5-face ((t (:foreground ,{n("ui.bracket.2")}))))
   `(rainbow-delimiters-depth-6-face ((t (:foreground ,{n("ui.bracket.3")}))))
   `(rainbow-delimiters-depth-7-face ((t (:foreground ,{n("ui.bracket.1")}))))
   `(rainbow-delimiters-depth-8-face ((t (:foreground ,{n("ui.bracket.2")}))))
   `(rainbow-delimiters-depth-9-face ((t (:foreground ,{n("ui.bracket.3")}))))
   `(rainbow-delimiters-mismatched-face ((t (:foreground ,{n("ui.bracket.unmatched")} :weight bold))))
   `(rainbow-delimiters-unmatched-face ((t (:foreground ,{n("ui.bracket.unmatched")} :weight bold))))

   ;; Org mode (Emacs-only; references palette names directly, not roles)
   `(org-document-title ((t (:foreground ,orange :weight bold :height 1.5))))
   `(org-document-info ((t (:foreground ,fg :slant italic))))
   `(org-document-info-keyword ((t (:foreground ,fg_muted :slant italic))))
   `(org-meta-line ((t (:foreground ,fg_muted :slant italic))))
   `(org-ellipsis ((t (:foreground ,fg_muted))))
   `(org-list-dt ((t (:foreground ,cyan :weight bold))))
   `(org-checkbox ((t (:foreground ,purple :weight bold))))
   `(org-checkbox-statistics-todo ((t (:foreground ,red))))
   `(org-checkbox-statistics-done ((t (:foreground ,fg_muted))))
   `(org-level-1 ((t (:foreground ,purple :height 1.0))))
   `(org-level-2 ((t (:foreground ,blue :height 1.0))))
   `(org-level-3 ((t (:foreground ,green :height 1.0))))
   `(org-level-4 ((t (:foreground ,purple :height 1.0))))
   `(org-level-5 ((t (:foreground ,blue :height 1.0))))
   `(org-level-6 ((t (:foreground ,green :height 1.0))))
   `(org-level-7 ((t (:foreground ,purple :height 1.0))))
   `(org-level-8 ((t (:foreground ,blue :height 1.0))))
   `(org-level-9 ((t (:foreground ,green :height 1.0))))
   `(org-tag ((t (:foreground ,fg_muted :slant italic))))
   `(org-verbatim ((t (:foreground ,red :slant italic))))
   `(org-code ((t (:foreground ,yellow :background ,overlay))))
   `(org-block ((t (:background ,overlay))))
   `(org-block-begin-line ((t (:background ,overlay :foreground ,fg_muted :slant italic))))
   `(org-block-end-line ((t (:background ,overlay :foreground ,fg_muted :slant italic))))
   `(org-drawer ((t (:foreground ,fg_muted))))
   `(org-special-keyword ((t (:foreground ,fg_muted))))
   `(org-property-value ((t (:foreground ,fg_muted))))
   `(org-done ((t (:foreground ,fg_muted))))
   `(org-headline-done ((t (:foreground ,fg_muted))))
   `(org-table ((t (:foreground ,blue))))
   ; Date-related
   `(org-date ((t (:foreground ,yellow))))
   `(org-time-grid ((t (:foreground ,yellow))))
   `(org-scheduled ((t (:foreground ,fg))))
   `(org-scheduled-today ((t (:foreground ,fg))))
   `(org-scheduled-previously ((t (:foreground ,orange))))
   `(org-imminent-deadline ((t (:foreground ,red))))
   `(org-upcoming-deadline ((t (:foreground ,yellow))))
   `(org-upcoming-distant-deadline ((t (:foreground ,yellow))))
   ; Agenda
   `(org-agenda-done ((t (:foreground ,fg_muted))))
   `(org-agenda-structure ((t (:foreground ,blue))))
   ; Habit
   `(org-habit-ready-face ((t (:background ,green_bg :foreground ,fg))))
   `(org-habit-overdue-face ((t (:background ,red_bg :foreground ,fg))))
   `(org-habit-clear-future-face ((t (:background ,raised :foreground ,fg))))
   `(org-habit-clear-face ((t (:background ,green_bg :foreground ,fg))))
   `(org-habit-alert-future-face ((t (:background ,red_bg :foreground ,fg))))
   `(org-habit-alert-face ((t (:background ,yellow_bg :foreground ,fg))))

   ;; Treemacs
   ; Structure
   `(treemacs-root-face ((t (:foreground ,purple :weight bold :height 1.1))))
   `(treemacs-root-unreadable-face ((t (:foreground ,fg_muted :weight bold :height 1.1 :strike-through t))))
   `(treemacs-directory-face ((t (:foreground ,fg))))
   `(treemacs-directory-collapsed-face ((t (:foreground ,fg_muted))))
   `(treemacs-file-face ((t (:foreground ,fg))))
   `(treemacs-tags-face ((t (:foreground ,purple))))
   `(treemacs-term-node-face ((t (:foreground ,yellow))))
   ; nerd-icons theme faces -- default to orange, which fights the palette
   `(treemacs-nerd-icons-root-face ((t (:foreground ,purple))))
   `(treemacs-nerd-icons-file-face ((t (:foreground ,fg_muted))))
   ; Window chrome -- base bg matches what solaire-global-mode gives side windows
   `(treemacs-window-background-face ((t (:background ,base))))
   `(treemacs-hl-line-face ((t (:background ,selection :extend t))))
   `(treemacs-fringe-indicator-face ((t (:foreground ,purple))))
   `(treemacs-header-button-face ((t (:foreground ,purple :weight bold))))
   ; Git status -- these must not collide with each other or with plain files
   `(treemacs-git-unmodified-face ((t (:foreground ,fg))))
   `(treemacs-git-modified-face ((t (:foreground ,{n("git.modified")}))))
   `(treemacs-git-added-face ((t (:foreground ,{n("git.added")}))))
   `(treemacs-git-untracked-face ((t (:foreground ,{n("git.untracked")}))))
   `(treemacs-git-renamed-face ((t (:foreground ,{n("git.renamed")}))))
   `(treemacs-git-ignored-face ((t (:foreground ,{n("git.ignored")}))))
   `(treemacs-git-conflict-face ((t (:foreground ,{n("git.conflict")} :weight bold))))
   `(treemacs-git-commit-diff-face ((t (:foreground ,fg_muted :slant italic))))
   ; Feedback
   `(treemacs-marked-file-face ((t (:background ,red_bg :foreground ,yellow :weight bold))))
   `(treemacs-on-success-pulse-face ((t (:background ,green_bg :foreground ,fg :extend t))))
   `(treemacs-on-failure-pulse-face ((t (:background ,red_bg :foreground ,fg :extend t))))
   `(treemacs-peek-mode-indicator-face ((t (:background ,green_bg :foreground ,fg))))
   `(treemacs-async-loading-face ((t (:foreground ,fg_muted :slant italic :height 0.8))))
   ; Help buffer
   `(treemacs-help-title-face ((t (:foreground ,purple :weight bold))))
   `(treemacs-help-column-face ((t (:foreground ,yellow :weight bold :underline t))))

  ))

;; NOTE: Private Eglot decoder [ SOURCE: https://github.com/emacs-mirror/emacs/blob/master/lisp/progmodes/eglot.el ]
;; TODO(human): Add Documentation
(defun bytemancer--rust-token (decoded)
  (if (not (derived-mode-p 'rust-ts-mode 'rust-mode))
      decoded
    (let* ((kind (caar decoded))
           (modifiers (cdar decoded))
           (face (or (and (member "defaultLibrary" modifiers)
                          (cdr (assoc (concat kind ".defaultLibrary") bytemancer--rust-faces)))
                     (and (member "readonly" modifiers)
                          (cdr (assoc (concat kind ".readonly") bytemancer--rust-faces)))
                     (cdr (assoc kind bytemancer--rust-faces)))))
      (if face (append decoded (list face)) decoded))))

;; TODO(human): Add Documentation
(defun bytemancer--sync-rust (theme)
  (when (and (eq theme 'bytemancer) (fboundp 'eglot--semtok-decode-token))
    (if (custom-theme-enabled-p 'bytemancer)
        (advice-add 'eglot--semtok-decode-token :filter-return #'bytemancer--rust-token)
      (advice-remove 'eglot--semtok-decode-token #'bytemancer--rust-token))
    (dolist (buffer (buffer-list))
      (with-current-buffer buffer
        (when (and (bound-and-true-p eglot-semantic-tokens-mode)
                   (derived-mode-p 'rust-ts-mode 'rust-mode))
          (font-lock-flush))))))

(when (boundp 'enable-theme-functions)
  (add-hook 'enable-theme-functions #'bytemancer--sync-rust)
  (add-hook 'disable-theme-functions #'bytemancer--sync-rust)
  (with-eval-after-load 'eglot (bytemancer--sync-rust 'bytemancer)))

;;;###autoload
(when load-file-name
  (add-to-list 'custom-theme-load-path
               (file-name-as-directory (file-name-directory load-file-name))))

(provide-theme 'bytemancer)
;;; bytemancer-theme.el ends here
"""

    return [OutputFile("emacs/bytemancer-theme.el", content)]
