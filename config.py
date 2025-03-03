# config.py


APP_NAME = "Athena-2 Client Application"
WINDOW_SIZE = '1380x720'
SIDEBAR_WIDTH = 200

TEXTS = {
    "footer_text": "COPYRIGHT © 2024 Devolved AI - ALL RIGHTS RESERVED"
}



COLORS = {

    # Section-specific background colors (for the first row)
    "section_bg_row_1_col_1": "#eeeded",  # Tomato for "Total Rewards"
    "section_bg_row_1_col_2": "#eeeded",  # Steel blue for "Total Raw Data"
    "section_bg_row_1_col_3": "#eeeded",  # Lime green for "Total Structured Data"

    # Section Colors for other rows
    "section_bg": "#1E212A",          # Default background for sections
    "section_fg": "#F0F0F0",            # Default text color for sections

    "section_highlight_bg": "#eeeded", # Highlighted section background color
    "section_highlight_fg": "#211c1c",   # Highlighted section text color

    "logout_bg": "#e53935",  # Background color for the logout button
    "logout_hover": "#d32f2f",  # Hover color for the logout button
    "success": '#4CAF50',
    "card_bg": {
        "light": "#e7eaea",
        "dark": "#1E212A"
    },
    "card_txt_color": {
        "light": "#1E212A",
        "dark": "#D6EBF2"
    },
    "notification_read":{
        "light": "#dfe3e3",
        "dark": "#33363d"    
    },
    "notification_unread":{
        "light": "#eff0f0",
        "dark": "#24272f" 
    }
    
}
ICONS = {

    # Dashboard
    "rewards": {
        "light": "icons_new/reward_l.png",
        "dark": "icons_new/reward_d.png"
    },
    "upload_icon": {
        "light": "icons_new/total_process_data_l.png",
        "dark": "icons_new/total_process_data_d.png"
    },
    "finetuned": {
        "light": "icons_new/finetune_model_l.png",
        "dark": "icons_new/finetune_model_d.png"
    },
    "wallet": {
        "light": "icons_new/wallet_l.png",
        "dark": "icons_new/wallet_d.png"
    },
    "upload_icon2": {
        "light": "icons_new/decentralized_upload_l.png",
        "dark": "icons_new/decentralized_upload_d.png"
    },
    "last_login": {
        "light": "icons_new/login_l.png",
        "dark": "icons_new/login_d.png"
    },
    "winner": {
        "light": "icons_new/winner_l.png",
        "dark": "icons_new/winner_d.png"
    },

    # Side Bar
    "wallet": {
        "light": "icons_new/wallet_d.png",  
        "dark": "icons_new/wallet_l.png"    
    },
    "dashboard": {
        "light": "icons_new/dashboard_d.png",  
        "dark": "icons_new/dashboard_l.png"    
    },
    "competition": {
        "light": "icons_new/competition_d.png",  
        "dark": "icons_new/competition_l.png"    
    },
    "Training_model": {
        "light": "icons_new/training_d.png",  
        "dark": "icons_new/training_l.png"    
    },
    "dot": {
        "light": "icons_new/dot_d.png",  
        "dark": "icons_new/dot.png"      
    },
    "profile": {
        "light": "icons_new/profile_d.png",  
        "dark": "icons_new/profile_l.png"    
    },
    "history": {
        "light": "icons_new/history_d.png",  
        "dark": "icons_new/history_l.png"    
    },
    "logout": {
        "light": "icons_new/logout_d.png",  
        "dark": "icons_new/logout_l.png"    
    },
    # Header Bar
    "logo": {
        "light": "icons_new/logo_l.png",  
        "dark": "icons_new/logo_d.png"    
    },
    "notification": {
        "light": "icons_new/notification_d.png",  
        "dark": "icons_new/notification_l.png"    
    },
    "profile_icon": {
        "light": "icons_new/profile_d.png",  
        "dark": "icons_new/profile_l.png"    
    },
    # Profile Bar
    "profile_image": {
        "light": "icons_new/profile_d.png",
        "dark": "icons_new/profile_l.png"
    },
    "upload": {
        "light": "icons_new/upload.png",
        "dark": "icons_new/upload_w.png"
    },
    # Profile Bar
    "logo_text": {
        "light": "icons_new/logo_txt_d.png",
        "dark": "icons_new/logo_txt_d.png"
    },

}


Training_info ={

  "training_metrics": {
    "epoch": 5,
    "total_epochs": 10,
    "batch_size": 32,
    "steps": 1000,
    "learning_rate": 0.0001,
    "loss": {
      "training_loss": 0.5678,
      "validation_loss": 0.6023
    },
    "accuracy": {
      "training_accuracy": 0.85,
      "validation_accuracy": 0.81
    },
    "evaluation_metrics": {
      "perplexity": 12.34,
      "bleu_score": 45.6,
      "rouge_l": 34.8,
      "f1_score": 0.75
    },
    "gradient_norm": 0.0012,
    "gradient_updates": 12000,
    "overfitting_detected": False
  },
  "hardware_metrics": {
    "gpu_usage": "95%",
    "gpu_memory_used": "10GB/12GB",
    "cpu_usage": "50%",
    "ram_usage": "16GB/32GB",
    "training_time_per_epoch": "1h 45m"
  },
  "early_stopping": {
    "enabled": False,
    "patience": 3,
    "current_no_improvement_epochs": 1
  },
  "hyperparameters": {
    "optimizer": "AdamW",
    "learning_rate_scheduler": "CosineAnnealing",
    "warmup_steps": 1000,
    "weight_decay": 0.01,
    "gradient_accumulation_steps": 4
  }
}
