+++
title = "GetIsWorldEventInstanceUnitPinIconAnimated"
api_version = "101051"
category = "Group & Instance"
+++

# GetIsWorldEventInstanceUnitPinIconAnimated

Checks whether the icon for a specific world event instance unit pin is currently animated.

## Signature

```lua
GetIsWorldEventInstanceUnitPinIconAnimated(*integer* _worldEventInstanceId_, *string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| worldEventInstanceId | integer | The unique identifier for the world event instance. |
| unitTag | string | The unit tag of the world event unit pin. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAnimated | bool | `true` if the icon is animated, `false` otherwise. |

## Example

```lua
local isAnimated = GetIsWorldEventInstanceUnitPinIconAnimated(12345, "player")
