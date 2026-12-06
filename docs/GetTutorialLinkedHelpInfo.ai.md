+++
title = "GetTutorialLinkedHelpInfo"
api_version = "101051"
category = "General"
+++

# GetTutorialLinkedHelpInfo

Retrieves the help category index and help index linked to a specific tutorial.

## Signature

```lua
GetTutorialLinkedHelpInfo(tutorialIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tutorialIndex | luaindex | The index of the tutorial. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| helpCategoryIndex | luaindex:nilable | The index of the help category. |
| helpIndex | luaindex:nilable | The index of the help item. |

## Example

```lua
local helpCategoryIndex, helpIndex = GetTutorialLinkedHelpInfo(tutorialIndex)
