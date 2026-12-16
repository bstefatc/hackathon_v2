import * as React from "react";
import { cn } from "@/lib/utils";

/** A grey loading block; hidden from assistive technology. */
export function Skeleton({ className, ...props }: React.HTMLAttributes<HTMLDivElement>) {
  return <div aria-hidden="true" className={cn("animate-pulse rounded-md bg-border", className)} {...props} />;
}
