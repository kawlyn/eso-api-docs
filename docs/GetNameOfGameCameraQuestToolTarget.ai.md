+++
title = "GetNameOfGameCameraQuestToolTarget"
api_version = "101051"
category = "General"
+++

# GetNameOfGameCameraQuestToolTarget

Gets the name of the quest tool target currently targeted by the game camera.

## Signature

```lua
GetNameOfGameCameraQuestToolTarget()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the quest tool target currently targeted by the game camera. |

## Example

```lua
self.interactContext:SetText(GetNameOfGameCameraQuestToolTarget())
