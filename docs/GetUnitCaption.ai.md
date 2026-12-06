+++
title = "GetUnitCaption"
api_version = "101051"
category = "General"
+++

# GetUnitCaption

Retrieves the caption string for a given unit.

## Signature

```lua
GetUnitCaption(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag for the target unit. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| caption | string | The caption string for the unit. |

## Example

```lua
local unitTag = "player"
local unitCaption = GetUnitCaption(unitTag)
if unitCaption then
    caption = zo_strformat(SI_TOOLTIP_UNIT_CAPTION, unitCaption)
end
