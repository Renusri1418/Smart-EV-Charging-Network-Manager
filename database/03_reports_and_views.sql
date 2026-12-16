
USE SmartEVChargingDB;
GO

-- VIEW: Station Utilisation

USE SmartEVChargingDB;
GO

CREATE OR ALTER VIEW vw_StationUtilisation AS
SELECT
    s.StationID,
    s.StationName,
    s.City,
    COUNT(DISTINCT c.ChargerID) AS TotalChargers,
    CAST(
        COALESCE(
            SUM(
                CASE
                    WHEN cs.ActualStartTime >= '2026-11-01'
                     AND cs.ActualEndTime < '2026-11-16'
                    THEN DATEDIFF(
                        MINUTE,
                        cs.ActualStartTime,
                        cs.ActualEndTime
                    )
                    ELSE 0
                END
            ), 0
        ) / 60.0
        /
        NULLIF(
            COUNT(DISTINCT c.ChargerID) * 360.0,
            0
        ) * 100
        AS DECIMAL(10,2)
    ) AS UtilisationPercentage
FROM Station s
LEFT JOIN Charger c
    ON s.StationID = c.StationID
LEFT JOIN Reservation r
    ON c.ChargerID = r.ChargerID
LEFT JOIN ChargingSession cs
    ON r.ReservationID = cs.ReservationID
GROUP BY
    s.StationID,
    s.StationName,
    s.City;
GO

-- REPORT 1
SELECT *
FROM vw_StationUtilisation
ORDER BY UtilisationPercentage DESC;
GO


-- REPORT 2: Revenue by City
SELECT
    s.City,
    SUM(i.Amount) AS TotalRevenue
FROM Invoice i
JOIN ChargingSession cs ON i.SessionID = cs.SessionID
JOIN Reservation r ON cs.ReservationID = r.ReservationID
JOIN Charger c ON r.ChargerID = c.ChargerID
JOIN Station s ON c.StationID = s.StationID
WHERE i.PaymentStatus = 'Paid'
GROUP BY s.City
ORDER BY TotalRevenue DESC;
GO

-- REPORT 3: Drivers Ranked by Energy Consumed
SELECT
    d.DriverID,
    d.DriverName,
    SUM(cs.EnergyDelivered) AS TotalEnergyConsumed
FROM Driver d
JOIN Reservation r ON d.DriverID = r.DriverID
JOIN ChargingSession cs ON r.ReservationID = cs.ReservationID
GROUP BY d.DriverID, d.DriverName
ORDER BY TotalEnergyConsumed DESC;
GO
