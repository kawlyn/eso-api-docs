+++
title = "GetTutorialDisplayPriority"
api_version = "101051"
category = "General"
+++

# GetTutorialDisplayPriority

Returns the display priority of a tutorial based on its index.

## Signature

```lua
GetTutorialDisplayPriority(luaindex tutorialIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tutorialIndex | luaindex | The index of the tutorial. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayPriority | integer | The display priority of the tutorial. |

## Example

```lua
local priority = GetTutorialDisplayPriority(tutorialIndex)
