import { clsx, type ClassValue } from "clsx";
import { useEffect } from "react";
import { twMerge } from "tailwind-merge";

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

/** Sets `<title>` to "<Screen> · Station cards · NPE". */
export function usePageTitle(screen: string) {
  useEffect(() => {
    document.title = `${screen} · Station cards · NPE`;
  }, [screen]);
}
