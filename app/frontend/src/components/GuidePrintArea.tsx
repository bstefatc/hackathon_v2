import { useState } from "react";
import { flushSync } from "react-dom";
import { stamp } from "@/lib/text";
import type { GuidePrintResult } from "@/lib/types";

/** SG-07 layout: one `.pb` page per sheet and for the contents page. Hidden on screen, shown by `@media print`. */
export function GuidePrintArea({ job, contentsFirst }: { job: GuidePrintResult; contentsFirst: boolean }) {
  const contents = (
    <section key="contents" className="pb">
      <h1 className="font-serif text-[24pt] font-bold">Station guide: {job.contents.station_name}</h1>
      <p className="text-[16pt]">Contents. Look here first, then go to the hall&apos;s responsible.</p>
      {job.contents.groups.map((g) => (
        <div key={g.topic} className="mt-4">
          <h2 className="text-[16pt] font-bold">{g.topic}</h2>
          <ul className="space-y-1">
            {g.items.map((item) => (
              <li key={item.question} className="text-[16pt]">
                {item.question}
                {Object.entries(item.translations).map(([lang, text]) => (
                  <span key={lang} className="block text-[11pt]">
                    {text}
                  </span>
                ))}
              </li>
            ))}
          </ul>
        </div>
      ))}
      <p className="mt-6 text-[11pt]">
        Contents printed {stamp(job.contents.printed_at)}. Replace the earlier contents page.
      </p>
    </section>
  );
  const sheets = job.sheets.map((s) => (
    <section key={s.question_id} className="pb">
      <p className="text-[11pt]">
        {s.station_name} · {s.topic}
      </p>
      <h1 className="font-serif text-[24pt] font-bold">{s.heading}</h1>
      {s.blocks.map((b) => (
        <div key={b.language} className="mt-4">
          {b.kind === "machine" && (
            <p className="text-[11pt]">({b.language_name}, machine translation)</p>
          )}
          {b.kind === "missing" && <p className="text-[11pt]">({b.language_name})</p>}
          {b.language !== "en" && <p className="text-[16pt] font-bold">{b.question}</p>}
          <p className="text-[16pt]">{b.answer}</p>
        </div>
      ))}
      <p className="mt-6 text-[11pt]">
        Checked by: {s.checked_by.toLowerCase()}, {s.checked_at}. Printed {stamp(s.printed_at)}. Put it in place of
        the earlier sheet with this question.
      </p>
    </section>
  ));
  return (
    <div id="print-area" className="hidden text-black print:block">
      {contentsFirst ? [contents, ...sheets] : [...sheets, contents]}
    </div>
  );
}

/** Holds the print job: `run` calls the API, renders the print area synchronously, then opens the print dialog. */
export function useGuidePrint() {
  const [job, setJob] = useState<{ result: GuidePrintResult; contentsFirst: boolean } | null>(null);
  const run = async (call: () => Promise<GuidePrintResult>, contentsFirst = false) => {
    const result = await call();
    flushSync(() => setJob({ result, contentsFirst }));
    window.print();
    return result;
  };
  const area = job ? <GuidePrintArea job={job.result} contentsFirst={job.contentsFirst} /> : null;
  return { run, area };
}
