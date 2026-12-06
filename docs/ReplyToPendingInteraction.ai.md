+++
title = "ReplyToPendingInteraction"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# ReplyToPendingInteraction

Confirms or cancels a pending interaction based on the provided boolean value.

## Signature

```lua
ReplyToPendingInteraction(bool isConfirmed)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| isConfirmed | bool | Indicates whether the interaction was confirmed or cancelled. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ReplyToPendingInteraction(false)
