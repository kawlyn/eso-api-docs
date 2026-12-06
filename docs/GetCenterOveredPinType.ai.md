+++
title = "GetCenterOveredPinType"
api_version = "101051"
category = "General"
+++

# GetCenterOveredPinType

Returns the type of the pin currently centered on the compass.

## Signature

```lua
GetCenterOveredPinType(*luaindex* _centerOveredPinIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| centerOveredPinIndex | luaindex | The index of the pin centered on the compass. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| type | [MapDisplayPinType|#MapDisplayPinType] | The type of the pin. |

## Example

```lua
local pinType = self.container:GetCenterOveredPinType(centeredPinIndex)
