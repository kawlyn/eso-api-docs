+++
title = "ReplayLastInteractVO"
api_version = "101051"
category = "General"
+++

# ReplayLastInteractVO

Triggers the replay of the last voice-over interaction dialogue.

## Signature

```lua
ReplayLastInteractVO()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
-- Example usage in a button click handler
local button = self:GetNamedChild("ReplayButton")
button:SetHandler("OnClicked", function(buttonControl, button)
    if button == MOUSE_BUTTON_INDEX_LEFT then
        ReplayLastInteractVO()
    end
end)
