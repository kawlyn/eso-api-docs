+++
title = "GetLocationName"
api_version = "101051"
category = "General"
+++

# GetLocationName

Returns the name of a world based on the provided world ID.

## Signature

```lua
GetLocationName(*integer* _worldId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| worldId | integer | The ID of the world to get the name for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| worldName | string | The name of the world. |

## Example

```lua
local locationName = GetLocationName(1)
print(locationName)
