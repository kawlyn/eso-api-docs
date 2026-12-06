+++
title = "IsCutsceneActive"
api_version = "101051"
category = "General"
+++

# IsCutsceneActive

Checks whether a cutscene is currently active.

## Signature

```lua
IsCutsceneActive()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isCutsceneActive | bool | True if a cutscene is active, otherwise false. |

## Example

```lua
if IsCutsceneActive() then
    -- Logic to handle active cutscene
end
