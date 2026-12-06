+++
title = "GetPOIPinIcon"
api_version = "101051"
category = "General"
+++

# GetPOIPinIcon

Returns the icon and pin type for a specific POI ID.

## Signature

```lua
GetPOIPinIcon(integer poiId, bool checkNearby)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| poiId | integer | The ID of the POI. |
| checkNearby | bool | Whether to check nearby POIs. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The texture name of the POI pin icon. |
| poiPinType | [MapDisplayPinType|#MapDisplayPinType] | The type of the POI pin. |

## Example

```lua
local DONT_ENFORCE_NEARBY = false
local icon = GetPOIPinIcon(activityId, DONT_ENFORCE_NEARBY)
