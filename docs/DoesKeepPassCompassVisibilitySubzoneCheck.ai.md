+++
title = "DoesKeepPassCompassVisibilitySubzoneCheck"
api_version = "101051"
category = "General"
+++

# DoesKeepPassCompassVisibilitySubzoneCheck

Checks whether a keep passes the visibility requirement for the compass subzone based on the provided keep ID and battleground context.

## Signature

```lua
DoesKeepPassCompassVisibilitySubzoneCheck(*integer* _keepId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep to check. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| doesPassVisibilityCheck | bool | True if the keep passes the visibility check, otherwise false. |

## Example

```lua
if DoesKeepPassCompassVisibilitySubzoneCheck(keepId, bgContext) then
