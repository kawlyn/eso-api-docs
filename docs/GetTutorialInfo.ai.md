+++
title = "GetTutorialInfo"
api_version = "101051"
category = "General"
+++

# GetTutorialInfo

Retrieves the title, description, and display priority for a specific tutorial index.

## Signature

```lua
GetTutorialInfo(luaindex tutorialIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tutorialIndex | luaindex | The index of the tutorial to retrieve information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| title | string | The title text of the tutorial. |
| description | string | The description text of the tutorial. |
| displayPriority | integer | The display priority of the tutorial. |

## Example

```lua
local title, description, priority = GetTutorialInfo(1)
