+++
title = "IsCenterOveredPinSuppressed"
api_version = "101051"
category = "General"
+++

# IsCenterOveredPinSuppressed

Checks whether a pin currently displayed in the center of the compass is suppressed (hidden).

## Signature

```lua
IsCenterOveredPinSuppressed(luaindex centerOveredPinIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| centerOveredPinIndex | luaindex | The index of the pin in the center of the compass container. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| suppressed | bool | `true` if the pin is suppressed, `false` otherwise. |

## Example

```lua
if not self.container:IsCenterOveredPinSuppressed(i) then
    -- Logic to handle the pin
end
