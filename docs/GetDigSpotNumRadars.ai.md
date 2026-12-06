+++
title = "GetDigSpotNumRadars"
api_version = "101051"
category = "General"
+++

# GetDigSpotNumRadars

Returns the current and maximum number of radars for a dig spot.

## Signature

```lua
GetDigSpotNumRadars()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| current | integer | The current number of radars. |
| max | integer | The maximum number of radars. |

## Example

```lua
local current, max = GetDigSpotNumRadars()
print("Radar progress: " .. current .. " / " .. max)
