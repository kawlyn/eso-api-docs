+++
title = "SetState"
api_version = "101051"
category = "General"
+++

# SetState

Sets the state of a control or scene group.

## Signature

```lua
SetState(string state)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| state | string | The state to set. Examples include `BSTATE_NORMAL`, `BSTATE_DISABLED`, `SCENE_GROUP_HIDDEN`, and `SCENE_GROUP_SHOWING`. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local button = GetControl(...)
button:SetState(BSTATE_NORMAL, false)
lastSceneGroup:SetState(SCENE_GROUP_HIDDEN)
