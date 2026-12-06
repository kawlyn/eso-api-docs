+++
title = "OnSelectedDigToolChanged"
api_version = "101051"
category = "General"
+++

# OnSelectedDigToolChanged

Notifies the system that the currently selected digging tool has changed.

## Signature

```lua
OnSelectedDigToolChanged()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
function ZO_AntiquityDigging:SelectTool(activeSkill)
    SetSelectedDiggingActiveSkill(activeSkill)
    OnSelectedDigToolChanged()
end
