+++
title = "GetWorldEventInstanceUnitPinType"
api_version = "101051"
category = "Group & Instance"
+++

# GetWorldEventInstanceUnitPinType

Returns the pin type for a specific unit associated with a world event instance.

## Signature

```lua
GetWorldEventInstanceUnitPinType(*integer* _worldEventInstanceId_, *string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| worldEventInstanceId | integer | The ID of the world event instance. |
| unitTag | string | The tag of the unit. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pinType | [MapDisplayPinType|#MapDisplayPinType] | The pin type for the specified unit. |

## Example

```lua
local pinType = GetWorldEventInstanceUnitPinType(worldEventInstanceId, unitTag)
