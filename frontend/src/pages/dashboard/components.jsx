import React from "react";
import "./dashboard.css";

export const SensorCard = ({ title, value, min, max }) => {
  const percent = (value - min) / (max - min);
  const offset = 180 ;
  const angle = percent * 180 - offset; // nửa vòng
  let color = "#26b98d";
  if (title == "Ánh sáng"){
    if (percent < 0.33) color = "#f44336";
    else if (percent <0.66) color = "#ff9800";
  }else{
    if (percent > 0.66) color = "#f44336";
    else if (percent > 0.33) color = "#ff9800";
  }
  
  return (
    <div className="sensor-card">
      <div className="gauge">
        <div className="gauge-bg" />
        <div
          className="gauge-fill"
          style={{
            transform: `rotate(${angle}deg)`,
            background: color,
          }}
        />
        <div className="gauge-center">
          <span>{value}</span>
        </div>
        <div style={{
          position: 'absolute', left: 20, bottom: 0, fontSize: 14, fontWeight: 500, color: '#009688'
          }}>{min}</div>
        <div style={{position: 'absolute', right: 20, bottom: 0, fontSize: 14, fontWeight: 500, color: '#009688'}}>{max}</div>
      </div>
      <button style={{
        background: '#009688',
        color: '#fff',
        border: 'none',
        borderRadius: 16,
        padding: '8px 24px',
        margin: '18px 0 2px 0',
        fontWeight: 500,
        fontSize: 16,
        cursor: 'default',
      }}>{title}</button>
    </div>
  );
};

export const DeviceControl = ({
  icon,
  label,
  isOn,
  isAuto,
  onToggle,
}) => {
  return (
    <div className="device-card" style={{display: 'flex', flexDirection: 'column', alignItems: 'center', minWidth: 200}}>
      <img src={icon} alt="" className="icon" style={{marginBottom: 8}} />
      <div className="switch">
        <div
          className={`toggle ${isOn ? "on" : ""} ${isAuto ? "disabled" : ""}`}
          onClick={() => !isAuto && onToggle()}
        />
      </div>
      <button style={{
        background: '#009688',
        color: '#fff',
        border: 'none',
        borderRadius: 16,
        padding: '6px 24px',
        margin: '10px 0 2px 0',
        fontWeight: 500,
        fontSize: 16,
        cursor: 'default',
      }}>{label}</button>
      <span style={{fontSize: 16, fontWeight: 500, color: '#009688'}}>{
      label == "Chế độ" ? (isAuto ? "Tự động" : "Thủ công") :
      (isOn ? "Bật": "Tắt")
      }</span>
    </div>
  );
};