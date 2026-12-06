+++
title = "GetHirelingCorrespondenceInfoByIndex"
api_version = "101051"
category = "General"
+++

# GetHirelingCorrespondenceInfoByIndex

Retrieves information about a specific hireling correspondence letter, including the sender, subject, message, and icon.

## Signature

```lua
GetHirelingCorrespondenceInfoByIndex(*[HirelingType|#HirelingType]* _hirelingType_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| hirelingType | [HirelingType|#HirelingType] | The type of hireling. |
| index | luaindex | The index of the correspondence. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| sender | string | The name of the sender. |
| subject | string | The subject line of the correspondence. |
| message | string | The body text of the correspondence. |
| icon | textureName | The icon associated with the correspondence. |

## Example

```lua
local hirelingType = 1
local index = 1
local _, subject, message = GetHirelingCorrespondenceInfoByIndex(hirelingType, index)
