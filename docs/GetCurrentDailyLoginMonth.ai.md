+++
title = "GetCurrentDailyLoginMonth"
api_version = "101051"
category = "General"
+++

# GetCurrentDailyLoginMonth

Returns the current month number from the daily login calendar.

## Signature

```lua
GetCurrentDailyLoginMonth()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| month | GregorianCalendarMonths | The current month number from the daily login calendar. |

## Example

```lua
local currentMonth = GetCurrentDailyLoginMonth()
local currentMonthName = GetString("SI_GREGORIANCALENDARMONTHS", currentMonth)
print(currentMonthName)
