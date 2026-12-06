+++
title = "GetHousingEditorHistoryCommandInfo"
api_version = "101051"
category = "General"
+++

# GetHousingEditorHistoryCommandInfo

Retrieves information about a specific command in the housing editor history.

## Signature

```lua
GetHousingEditorHistoryCommandInfo(*integer* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | integer | Index of the history entry to retrieve information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| commandType | [HousingEditorCommandType|#HousingEditorCommandType] | The type of command associated with the history entry. |
| itemName | string | The name of the item associated with the history entry. |
| icon | textureName | The texture name for the icon associated with the history entry. |

## Example

```lua
local commandType, name, icon = GetHousingEditorHistoryCommandInfo(nextIndex)
