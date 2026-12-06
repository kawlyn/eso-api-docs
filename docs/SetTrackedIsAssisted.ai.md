+++
title = "SetTrackedIsAssisted"
api_version = "101051"
category = "General"
+++

# SetTrackedIsAssisted

Sets the assisted state for a tracked item.

## Signature

```lua
SetTrackedIsAssisted(*[TrackedDataType|#TrackedDataType]* _trackType_, *bool* _assisted_, *integer* _param1_, *integer* _param2_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trackType | TrackedDataType | None |
| assisted | bool | None |
| param1 | integer | None |
| param2 | integer | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetTrackedIsAssisted(TRACK_TYPE_QUEST, true, arg1, arg2)
