import type { ReactNode } from "react";
import { BrowserRouter, Navigate, Route, Routes, useParams } from "react-router-dom";
import RequireRole from "@/components/RequireRole";
import Shell from "@/components/Shell";
import Snow from "@/components/Snow";
import type { RouteKey } from "@/lib/roles";
import { SessionProvider } from "@/lib/session";
import Answer from "@/pages/Answer";
import Guide from "@/pages/Guide";
import Hall from "@/pages/Hall";
import Halls from "@/pages/Halls";
import NotFound from "@/pages/NotFound";
import Questionnaire from "@/pages/Questionnaire";
import Positions from "@/pages/Positions";
import Notes from "@/pages/Notes";
import Review from "@/pages/Review";
import Requests from "@/pages/Requests";
import RolePicker from "@/pages/RolePicker";
import CardEdit from "@/pages/CardEdit";
import Report from "@/pages/Report";
import Waiting from "@/pages/Waiting";
import StationCards from "@/pages/StationCards";

/** Opts in to React Router v7 behaviour now; also used by the test renderer. */
export const ROUTER_FUTURE = { v7_startTransition: true, v7_relativeSplatPath: true } as const;

/** A guarded route. Slices replace the `Placeholder` with their screen. */
function guarded(route: RouteKey, element: ReactNode) {
  return <RequireRole route={route}>{element}</RequireRole>;
}

/** The old workers screen is withdrawn (R1-19); its address now opens the positions. */
function WorkersRedirect() {
  const { stationId } = useParams();
  return <Navigate to={`/stations/${stationId}/positions`} replace />;
}

export function AppRoutes() {
  return (
    <Routes>
      <Route path="/" element={<RolePicker />} />
      <Route element={<Shell />}>
        <Route path="/halls" element={guarded("halls", <Halls />)} />
        <Route path="/halls/:hallId" element={guarded("hall", <Hall />)} />
        <Route path="/stations/:stationId/cards/:code?" element={guarded("station", <StationCards />)} />
        <Route
          path="/stations/:stationId/cards/:code/edit"
          element={guarded("station", <CardEdit />)}
        />
        <Route
          path="/stations/:stationId/cards/:code/history"
          element={guarded("station", <StationCards history />)}
        />
        <Route path="/stations/:stationId/positions" element={guarded("positions", <Positions />)} />
        <Route path="/stations/:stationId/workers" element={<WorkersRedirect />} />
        <Route path="/waiting" element={guarded("waiting", <Waiting />)} />
        <Route path="/requests" element={guarded("requests", <Requests />)} />
        <Route path="/stations/:stationId/notes" element={guarded("notes", <Notes />)} />
        <Route path="/questionnaire" element={guarded("questionnaire", <Questionnaire />)} />
        <Route path="/report" element={guarded("report", <Report />)} />
        <Route path="/stations/:stationId/guide" element={guarded("guide", <Guide />)} />
        <Route
          path="/stations/:stationId/guide/review"
          element={guarded("guide", <Review />)}
        />
        <Route
          path="/stations/:stationId/guide/:questionId"
          element={guarded("guide", <Answer />)}
        />
        <Route path="*" element={<NotFound />} />
      </Route>
    </Routes>
  );
}

export default function App() {
  return (
    <BrowserRouter future={ROUTER_FUTURE}>
      <Snow />
      <SessionProvider>
        <AppRoutes />
      </SessionProvider>
    </BrowserRouter>
  );
}
