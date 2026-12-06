+++
title = "InitializePendingDyes"
api_version = "101051"
category = "General"
+++

# InitializePendingDyes

Initializes pending dye changes within the restyle station interface.

## Signature

```lua
function InitializePendingDyes()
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
function ZO_RestyleSlotsSheet:UndoPendingChanges()
    InitializePendingDyes()
    ZO_RESTYLE_STATION_KEYBOARD:OnPendingDyesChanged()
    PlaySound(SOUNDS.DYEING_UNDO_CHANGES)
end
