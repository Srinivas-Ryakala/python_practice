use db313
CREATE TABLE WeatherStream (
    Id INT IDENTITY(1,1) PRIMARY KEY,
    TemperatureC FLOAT,
    TemperatureF FLOAT,
    WindSpeed FLOAT,
    WindDirection FLOAT,
    City NVARCHAR(100),
    CreatedAt DATETIME
)
select * from weatherstream;
