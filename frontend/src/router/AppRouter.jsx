import { BrowserRouter, Routes, Route } from "react-router-dom";
import Dashboard from "../pages/dashboard/dashboard";
// import Parking from "../pages/parking/parking";
// import Log from "../pages/log/log";

export default function AppRouter() {
    return (
        <BrowserRouter>
            <Routes>
                <Route path="/" element={<Dashboard />} />
                {/* <Route path="/parking" element={<Parking />} />
                <Route path="/log" element={<Log />} /> */}
            </Routes>
        </BrowserRouter>
    );
}