"use client";
import { useState, useRef, ChangeEvent} from 'react';
import './Upload.css'; // استيراد ملف الـ CSS

function ExperimentPage() {
    const [image, setImage] = useState<string | null>(null);
  const fileInputRef = useRef<HTMLInputElement | null>(null);

  const handleImageUploadClick = () => {
    fileInputRef.current?.click();
  };
 
  const handleImageChange = (event: ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (file) {
      const reader = new FileReader();
      reader.onloadend = () => {
        const result = reader.result;
        if (typeof result === 'string') {
          setImage(result);
        }
      };
      reader.readAsDataURL(file);
    }
  };
  const handleBack = () => {
    // هنا هتحطي اللوجيك اللي يرجع للصفحة اللي قبلها
    console.log('Back clicked');
  };

  const handleSave = () => {
    // هنا هتحطي اللوجيك اللي يحفظ البيانات
    console.log('Save clicked', image);
  };

  return (
    <div className="experiment-container">
      <h1 className="experiment-title">Experiment</h1>
      <div className="content-wrapper"> {/* ده المربع الكبير اللي هيضم كل المحتوى */}
      
        <div className="right-section"> {/* ده المربع اللي على اليمين */}
          <div
            className="upload-image-box"
            onClick={handleImageUploadClick}
          >
            {image ? (
              <img src={image} alt="Uploaded" className="uploaded-image" />
            ) : (
              'Upload Image'
            )}
          </div>
        
        </div>
      </div>
      <div className="left-section">
          <div className="tools-box">Tools</div>
          <div className="chemical-box">Chemical</div>
        </div>
      <input
        type="file"
        accept="image/*"
        onChange={handleImageChange}
        ref={fileInputRef}
        style={{ display: 'none' }}
      />
        <div className="buttons-section">
            <button className="back-button" onClick={handleBack}>
              Back
            </button>
            <button className="save-button" onClick={handleSave}>
              Save
            </button>
          </div>
    </div>
    
  );
}

export default ExperimentPage;