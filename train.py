import yaml
import torch
import torch.nn as nn
import sys

with open("config.yaml", "r") as f:
    config = yaml.safe_load(f)

def extract_config(config):
    model = config["model"]
    train_loader = config["dataloader"]["train"]
    val_loader = config["dataloader"]["val"]

    optimizer = config["optimizer"]
    scheduler = config.get("scheduler", None)
    criterion = config["criterion"]

    device = config["device"]

    epochs = config["training"]["epochs"]
    log_interval = config["logging"]["interval"]
    save_path = config["logging"]["save_dir"]

    return {
        "model": model,
        "train_loader": train_loader,
        "val_loader": val_loader,
        "optimizer": optimizer,
        "scheduler": scheduler,
        "criterion": criterion,
        "device": device,
        "epochs": epochs,
        "log_interval": log_interval,
        "save_path": save_path
    }

def train(model, dataloader, optimizer, criterion, device):
    model.train()
    total_loss = 0

    for batch in dataloader:
        inputs, labels = batch
        inputs, labels = inputs.to(device), labels.to(device)

        optimizer.zero_grad()
        outputs = model(inputs)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()

        total_loss += loss.item()
    return total_loss / len(dataloader), model

def validate(model, dataloader, criterion, device):
    model.eval()
    total_loss = 0

    with torch.no_grad():
        for batch in dataloader:
            inputs, labels = batch
            inputs, labels = inputs.to(device), labels.to(device)

            outputs = model(inputs)
            loss = criterion(outputs, labels)
            total_loss += loss.item()
    return total_loss / len(dataloader)