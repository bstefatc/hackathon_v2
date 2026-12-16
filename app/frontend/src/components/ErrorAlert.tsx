import { Alert } from "@/components/ui/alert";
import { Button } from "@/components/ui/button";

/** Inline red alert; with `onRetry` it offers "Try again". */
export default function ErrorAlert({ message, onRetry }: { message: string; onRetry?: () => void }) {
  return (
    <Alert variant="destructive" className="flex flex-wrap items-center gap-3">
      <span>{message}</span>
      {onRetry && (
        <Button variant="outline" onClick={onRetry}>
          Try again
        </Button>
      )}
    </Alert>
  );
}
