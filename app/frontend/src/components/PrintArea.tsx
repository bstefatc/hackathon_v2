import { stamp } from "@/lib/text";
import type { PrintPayload } from "@/lib/types";

/** The only thing the print stylesheet shows (R1-25). Hidden on screen, shown by `@media print`. */
export default function PrintArea({ payload }: { payload: PrintPayload }) {
  return (
    <div id="print-area" className="hidden border-[3px] border-black p-6 text-black print:block">
      <h1 className="font-serif text-[22pt] font-bold">{payload.title}</h1>
      {payload.machine && <p className="text-[12pt]">Machine translation (not checked by a reader)</p>}
      <p className="my-2 text-[12pt]">
        {payload.code} · {payload.board_code} · {payload.station_name} · Revision {payload.revision}
      </p>
      <ol className="list-decimal space-y-2 pl-8 text-[16pt]">
        {payload.steps.map((step, index) => (
          <li key={index}>{step}</li>
        ))}
      </ol>
      <p className="mt-6 text-[11pt]">
        Printed {stamp(payload.printed_at)}. It hangs until a new revision arrives. Take the old card down and throw it
        away.
      </p>
    </div>
  );
}
