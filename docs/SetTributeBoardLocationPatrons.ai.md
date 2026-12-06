+++
title = "SetTributeBoardLocationPatrons"
api_version = "101051"
category = "General"
+++

# SetTributeBoardLocationPatrons

Sets the location of the Tribute Board patrons on a control.

## Signature

```lua
SetTributeBoardLocationPatrons([TributeBoardLocation|#TributeBoardLocation] boardLocation)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| boardLocation | [TributeBoardLocation|#TributeBoardLocation] | Sets the location of the Tribute Board patrons. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if TRIBUTE:IsInputStyleMouse() and not IsInGamepadPreferredMode() then
    local control = NarrowTooltip
    InitializeTooltip(control, GuiRoot, anchor, offsetX, offsetY, TOPLEFT)
    control:SetTributeBoardLocationPatrons(boardLocation)
end
