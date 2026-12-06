+++
title = "GetCenterOveredPinDescription"
api_version = "101051"
category = "General"
+++

# GetCenterOveredPinDescription

Retrieves the description string of a pin currently centered on the compass.

## Signature

```lua
GetCenterOveredPinDescription(luaindex centerOveredPinIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| centerOveredPinIndex | luaindex | The index of the pin centered on the compass. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description string of the pin. |

## Example

```lua
local description = self.container:GetCenterOveredPinDescription(centeredPinIndex)
