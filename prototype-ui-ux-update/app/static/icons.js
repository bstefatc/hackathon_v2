// Draft by Codex, 15 December 2026. Not reviewed by the team.
const icon = (() => {
  const drawings = {
    pine: '<path d="M12 2 6 10h3l-5 6h4l-4 4h16l-4-4h4l-5-6h3z" fill="currentColor"/><path d="M12 21v2"/><path d="m9 15 3-3 3 3m-3-7v10" stroke="var(--surface)" stroke-width="1.3"/>',
    solder: '<path d="m3 21 4-4m-1-1 3 3 5-6-3-3zM9 9l6 6m-3-4 6-7a2 2 0 0 1 3 3l-7 6M13 21h8M5 12C1 9 8 7 4 3"/>',
    jig: '<path d="M3 3h5v8H3zM16 3h5v8h-5zM8 7h8M5 11v4h14v-4M12 15v6m-5 0h10"/><path d="M11 5v4m2-4v4" stroke="var(--brass)"/>',
    board: '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M2 9h5l3 3h4m0-8v4h4m-8 12v-4H6"/><circle cx="16" cy="12" r="2"/>',
    bolt: '<path d="M14 2 4 14h7l-1 8 10-13h-7z" fill="var(--surface)"/>',
    reject: '<path d="M3 12h5l1 3h6l1-3h5v8H3zM3 12l3-5m15 5-3-5M10 3l4 5m0-5-4 5"/>',
    battery: '<rect x="2" y="6" width="18" height="12" rx="2"/><path d="M22 10v4M5 12h4m-2-2v4m6-2h4"/>',
    chip: '<rect x="5" y="5" width="14" height="14" rx="2"/><path d="M9 9h6v6H9zM8 2v3m4-3v3m4-3v3M8 19v3m4-3v3m4-3v3M2 8h3m-3 4h3m-3 4h3m14-8h3m-3 4h3m-3 4h3"/>',
    press: '<path d="M3 21h18M5 21V4h14v17M5 8h14m-9 0v4h4V8m-6 4h8M8 21v-4h8v4M12 4V2"/>',
    wire: '<path d="M4 7V3m4 4V3M2 7h8v3a4 4 0 0 1-8 0zM6 14v2a5 5 0 0 0 10 0V8a3 3 0 0 1 6 0v5m-2 0h2v4h-2z"/>',
    heat: '<path d="M3 16h18v4H3zM6 12c-4-4 4-5 0-9m6 9c-4-4 4-5 0-9m6 9c-4-4 4-5 0-9"/>',
    bell: '<path d="M5 10a7 7 0 0 1 14 0c0 5 2 5 2 7H3c0-2 2-2 2-7ZM10 20a2 2 0 0 0 4 0M12 2v1"/>',
    shield: '<path d="M12 2 4 5v6c0 5 4 9 8 11 4-2 8-6 8-11V5zM9 12l2 2 4-5"/>',
    stop: '<path d="M8 2h8l6 6v8l-6 6H8l-6-6V8zM8 12h8"/>',
    printer: '<path d="M6 8V3h12v5M6 17H3a1 1 0 0 1-1-1v-6a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v6a1 1 0 0 1-1 1h-3M6 14h12v7H6zM17 11h1"/>',
    check: '<path d="m4 12 5 5L20 6"/>',
    lock: '<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M7 10V7a5 5 0 0 1 10 0v3m-5 5v2"/>',
    swap: '<path d="M3 7h17l-4-4m5 14H4l4 4M20 7l-4 4M4 17l4-4"/>',
    wiki: '<path d="M12 6Q8 3 2 5v14q6-2 10 1 4-3 10-1V5q-6-2-10 1v14"/>',
    history: '<path d="M3 4v6h6M3 10a9 9 0 1 1 2 8m7-11v5l4 2"/>',
    arrowLeft: '<path d="M21 12H3l7-7m-7 7 7 7"/>',
    next: '<path d="m9 5 7 7-7 7"/>',
    alert: '<path d="m12 3 10 17H2zM12 9v4m0 3v.2"/>',
    reset: '<path d="M4 4v6h6m-6 0a8 8 0 1 1 1 7"/>',
    close: '<path d="M5 5l14 14M5 19 19 5"/>',
    search: '<circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/>',
    plus: '<path d="M5 12h14M12 5v14"/>'
  };
  return (name, size = 20) => {
    const drawing = Object.hasOwn(drawings, name) ? drawings[name] : drawings.board;
    return `<svg aria-hidden="true" width="${Number(size)}" height="${Number(size)}" viewBox="0 0 24 24"
      fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${drawing}</svg>`;
  };
})();
