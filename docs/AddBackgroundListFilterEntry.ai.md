+++
title = "AddBackgroundListFilterEntry"
api_version = "101051"
category = "General"
+++

# AddBackgroundListFilterEntry

Adds an entry to a background list filter using the specified task ID and integer values.

## Signature

```lua
AddBackgroundListFilterEntry(*integer* _taskId_, *integer* _value1_, *integer* _value2_, *integer* _value3_, *integer* _value4_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| taskId | integer | The task ID for the filter entry. |
| value1 | integer | The first integer value for the filter entry. |
| value2 | integer | The second integer value for the filter entry. |
| value3 | integer | The third integer value for the filter entry. |
| value4 | integer | The fourth integer value for the filter entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
AddBackgroundListFilterEntry(searchTaskId, primaryKey, slotIndex)
