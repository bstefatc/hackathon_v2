import { useState } from "react";
import { Alert } from "@/components/ui/alert";
import { Button } from "@/components/ui/button";
import { Label } from "@/components/ui/label";
import { Textarea } from "@/components/ui/textarea";
import { ApiError, leaveNote } from "@/lib/api";

/** R1-32: the anonymous near-miss form. A refusal keeps the typed text. */
export default function NoteForm({ stationId, code, role }: { stationId: number; code: string; role: string | null }) {
  const [text, setText] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [done, setDone] = useState(false);

  const submit = async (event: React.FormEvent) => {
    event.preventDefault();
    setError(null);
    setDone(false);
    try {
      await leaveNote(stationId, code, text);
      setText("");
      setDone(true);
    } catch (e) {
      setError(e instanceof ApiError ? e.detail : "Could not leave the note.");
    }
  };

  return (
    <form onSubmit={submit} className="space-y-3 rounded-lg border p-4">
      <h3 id="near-miss-title" className="text-lg font-bold">
        A near miss with this card
      </h3>
      <p className="text-muted-foreground">
        No name. The note keeps only the card and the month: no shift, no time, nothing about who wrote it. Only the{" "}
        {role ? role.toLowerCase() : <strong>nobody: no responsible is assigned</strong>} reads it, to fix the card.
      </p>
      <Label htmlFor="near-miss-text">What happened, or nearly happened</Label>
      <Textarea id="near-miss-text" value={text} onChange={(e) => setText(e.target.value)} rows={3} />
      {error && <Alert variant="destructive">{error}</Alert>}
      {done && <Alert>Note left. Thank you.</Alert>}
      <Button type="submit">Leave a note</Button>
    </form>
  );
}
