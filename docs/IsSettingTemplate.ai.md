+++
title = "IsSettingTemplate"
api_version = "101051"
category = "General"
+++

# IsSettingTemplate

Checks whether the current state is a setting template, such as during character creation or race change.

## Signature

```lua
IsSettingTemplate()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSettingTemplate | bool | Returns true if the current state is a setting template. |

## Example

```lua
local isSettingTemplate = IsSettingTemplate() and "true" or "false"
print(isSettingTemplate)
