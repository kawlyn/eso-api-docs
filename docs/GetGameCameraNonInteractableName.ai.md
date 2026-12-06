+++
title = "GetGameCameraNonInteractableName"
api_version = "101051"
category = "General"
+++

# GetGameCameraNonInteractableName

Returns the name of the non-interactable object currently in the game camera.

## Signature

```lua
GetGameCameraNonInteractableName()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string:nilable | The name of the non-interactable object currently in the game camera, or nil if none. |

## Example

```lua
local nonInteractableName = GetGameCameraNonInteractableName()
if nonInteractableName then
    self.nonInteractText:SetText(zo_strformat(SI_TOOLTIP_FIXTURE_INSTANCE, nonInteractableName))
end
