import * as React from "react";
import { cn } from "@/lib/utils";

/** A styled native `<select>` (D-26): accessible and testable without Radix Select. */
const NativeSelect = React.forwardRef<HTMLSelectElement, React.SelectHTMLAttributes<HTMLSelectElement>>(
  ({ className, ...props }, ref) => (
    <select
      ref={ref}
      className={cn("min-h-[44px] w-full rounded-md border-2 border-input bg-card px-3 py-2 text-base", className)}
      {...props}
    />
  ),
);
NativeSelect.displayName = "NativeSelect";

export { NativeSelect };
