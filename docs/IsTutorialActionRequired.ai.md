+++
title = "IsTutorialActionRequired"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsTutorialActionRequired

Checks if a tutorial requires an action, such as clearing action required blockers or affecting auto-close timing.

## Signature

```lua
IsTutorialActionRequired(luaindex tutorialIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tutorialIndex | luaindex | The index of the tutorial to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isActionRequired | bool | True if the tutorial requires an action, false otherwise. |

## Example

```lua
local isActionRequired = IsTutorialActionRequired(tutorialIndex)
if isActionRequired then
    -- Logic to handle action required tutorial
end
