+++
title = "GetNumRewardsInCurrentDailyLoginMonth"
api_version = "101051"
category = "General"
+++

# GetNumRewardsInCurrentDailyLoginMonth

Returns the total number of rewards available in the current daily login month.

## Signature

```lua
GetNumRewardsInCurrentDailyLoginMonth()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numEntries | integer | The total number of rewards available in the current daily login month. |

## Example

```lua
local numRewardsInMonth = GetNumRewardsInCurrentDailyLoginMonth()
if 1 <= numRewardsInMonth then
    print("Daily login rewards are available.")
end
