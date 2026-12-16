import { Axe, BookOpen, Cpu, Gift, Scissors, Settings, type LucideIcon } from "lucide-react";
import { useCallback, useEffect, useState } from "react";
import { Link } from "react-router-dom";
import Bell from "@/components/Bell";
import Crumbs from "@/components/Crumbs";
import ErrorAlert from "@/components/ErrorAlert";
import { Card } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import { getHalls } from "@/lib/api";
import { plural } from "@/lib/text";
import type { HallTile } from "@/lib/types";
import { usePageTitle } from "@/lib/utils";

const ICONS: Record<HallTile["icon"], LucideIcon> = {
  chip: Cpu,
  saw: Axe,
  sew: Scissors,
  book: BookOpen,
  gift: Gift,
  gear: Settings,
};

export default function Halls() {
  usePageTitle("Halls");
  const [halls, setHalls] = useState<HallTile[] | null>(null);
  const [failed, setFailed] = useState(false);

  const load = useCallback(() => {
    setFailed(false);
    getHalls().then(setHalls, () => setFailed(true));
  }, []);
  useEffect(load, [load]);

  return (
    <div>
      <Crumbs items={[{ label: "Halls" }]} />
      {failed ? (
        <ErrorAlert message="Could not load the halls." onRetry={load} />
      ) : halls === null ? (
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3" aria-busy="true">
          {[1, 2, 3, 4, 5, 6].map((n) => (
            <Skeleton key={n} className="h-28" />
          ))}
        </div>
      ) : (
        <ul className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {halls.map((hall) => {
            const Icon = ICONS[hall.icon];
            return (
              <li key={hall.id}>
                <Card className="relative h-full p-0 transition-shadow hover:shadow-md">
                  <div className="absolute right-3 top-3 flex gap-2">
                    <Bell kind="red" count={hall.open_requests} />
                    <Bell kind="yellow" count={hall.open_questions} />
                  </div>
                  <Link to={`/halls/${hall.id}`} className="block rounded-lg p-5">
                    <Icon aria-hidden="true" className="mb-2 h-8 w-8 text-brand" />
                    <h2 className="mr-[84px] font-serif text-xl font-semibold">{hall.name}</h2>
                    <p className="text-muted-foreground">{plural("station", hall.station_count)}</p>
                  </Link>
                </Card>
              </li>
            );
          })}
        </ul>
      )}
      <p className="mt-6 text-sm text-muted-foreground">
        A red bell on a hall: open board change requests · A yellow bell: open questions in the station guides
      </p>
    </div>
  );
}
