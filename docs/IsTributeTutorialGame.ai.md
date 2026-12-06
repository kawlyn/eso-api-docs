+++
title = "IsTributeTutorialGame"
api_version = "101051"
category = "General"
+++

# IsTributeTutorialGame

Returns a boolean indicating whether the current game session is a tutorial for the Tribute system.

## Signature

```lua
IsTributeTutorialGame()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isTutorial | bool | True if the current game session is a tutorial for the Tribute system, otherwise false. |

## Example

```lua
if IsTributeTutorialGame() then
    return GetString(SI_TRIBUTE_SKIP_TUTORIAL_DIALOG_KEYBIND)
else
    return GetString(SI_TRIBUTE_VIEW_CONFINED_CARDS_ACTION)
end
