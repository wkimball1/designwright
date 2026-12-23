export function IconThemeToggle({ theme, onToggle }: { theme: "light" | "dark"; onToggle: () => void }) {
  return (
    <button type="button" aria-label={theme === "dark" ? "Switch to light theme" : "Switch to dark theme"} onClick={onToggle}>
      <span aria-hidden="true">{theme === "dark" ? "sun" : "moon"}</span>
    </button>
  );
}
