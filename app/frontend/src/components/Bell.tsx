import { Bell as BellIcon } from "lucide-react";
import { Badge } from "@/components/ui/badge";

export const RED_BELL = "Cards need to be updated";
export const YELLOW_BELL = "Instructions need to be updated";

/** A bell with a count; nothing at zero. Red = cards, yellow = guide questions. */
export default function Bell({ kind, count }: { kind: "red" | "yellow"; count: number }) {
  if (count <= 0) return null;
  const text = kind === "red" ? RED_BELL : YELLOW_BELL;
  return (
    <Badge
      variant={kind === "red" ? "destructive" : "warning"}
      role="img"
      aria-label={`${text}: ${count}`}
      title={text}
      className="gap-1"
    >
      <BellIcon aria-hidden="true" className="h-4 w-4" />
      <span aria-hidden="true">{count}</span>
    </Badge>
  );
}
