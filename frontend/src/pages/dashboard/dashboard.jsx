import React, { useEffect, useState } from "react";
import { SensorCard, DeviceControl } from "./components";
import { getSensors, setMode, toggleFan, toggleLight } from "../../service/api";

import fanIcon from "../../assets/fan.png";
import lightIcon from "../../assets/light.png";
import autoIcon from "../../assets/auto.png";
import parkingIcon from "../../assets/parking.png";

export default function Dashboard() {
  const [data, setData] = useState({
    temp: 41,
    humid: 67,
    bright: 30,
  });

  const [isAuto, setIsAuto] = useState(true);
  const [fan, setFan] = useState(false);
  const [light, setLight] = useState(false);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      const res = await getSensors();
      setData(res);
    } catch (err) {
      console.error(err);
    }
  };

  const handleMode = async () => {
    const newState = !isAuto
    setIsAuto(newState)
    await setMode(newState)
  }

  const handleFan = async () => {
    if (isAuto) return;
    const newState = !fan;
    setFan(newState);
    await toggleFan(newState);
  };

  const handleLight = async () => {
    if (isAuto) return;
    const newState = !light;
    setLight(newState);
    await toggleLight(newState);
  };

  return (
    <div>
      {/* HEADER */}
      <div className="header">
        <img className="header-logo" src={parkingIcon} />
        <h1>BK PARKING</h1>
      </div>
      <div className="layout">
        {/* SIDEBAR */}
        <div className="sidebar">
          <ul>
            <li className="active">≡ Dashboard</li>
            <li>≡ Bãi Đỗ Xe</li>
            <li>≡ Lịch sử hoạt động</li>
          </ul>
        </div>
        {/* MAIN CONTENT */}
        <div className="main">
          {/* Sensors */}
          <div className="sensor-row">
            <SensorCard title="Nhiệt độ" value={data.temp} min={0} max={60} />
            <SensorCard title="Độ ẩm" value={data.humid} min={0} max={100} />
            <SensorCard title="Ánh sáng" value={data.bright} min={0} max={100} />
          </div>
          {/* Devices */}
          <div className="device-row">
            <DeviceControl
              icon={autoIcon}
              label="Chế độ"
              isOn={isAuto}
              isAuto={false}
              onToggle={handleMode}
            />
            <DeviceControl
              icon={fanIcon}
              label="Quạt"
              isOn={fan}
              isAuto={isAuto}
              onToggle={handleFan}
            />
            <DeviceControl
              icon={lightIcon}
              label="Đèn"
              isOn={light}
              isAuto={isAuto}
              onToggle={handleLight}
            />
          </div>
        </div>
      </div>
    </div>
  );
}